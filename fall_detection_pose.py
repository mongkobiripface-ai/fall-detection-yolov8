import cv2
import numpy as np
from ultralytics import YOLO

# =========================
# CHỌN CHẾ ĐỘ
# =========================
# "dataset"  -> test 6 video
# "camera"   -> chạy camera realtime
MODE = "dataset"

# Nếu chạy camera DroidCam/iPhone
CAMERA_ID = 1

# ========================= 
# CONFIG
# =========================
MODEL_PATH = "yolov8n-pose.pt"

CONFIDENCE = 0.25
FRAME_WIDTH = 640
FRAME_HEIGHT = 480

ANGLE_THRESHOLD = 50
RATIO_THRESHOLD = 0.9
FALL_SCORE_THRESHOLD = 4

# Dataset
VIDEOS = [
    ("dataset/normal_01.mp4", "Normal"),
    ("dataset/normal_02.mp4", "Normal"),
    ("dataset/sitting_01.mp4", "Normal"),
    ("dataset/sitting_02.mp4", "Normal"),
    ("dataset/fall_01.mp4", "Fall"),
    ("dataset/fall_02.mp4", "Fall"),
]

# =========================
# LOAD MODEL
# =========================
model = YOLO(MODEL_PATH)


# =========================
# FUNCTIONS
# =========================

def valid_point(p):
    return p[0] > 0 and p[1] > 0


def calculate_body_angle(left_shoulder, right_shoulder, left_hip, right_hip):
    shoulder_mid = np.array([
        (left_shoulder[0] + right_shoulder[0]) / 2,
        (left_shoulder[1] + right_shoulder[1]) / 2
    ])

    hip_mid = np.array([
        (left_hip[0] + right_hip[0]) / 2,
        (left_hip[1] + right_hip[1]) / 2
    ])

    dx, dy = hip_mid - shoulder_mid
    angle = abs(np.degrees(np.arctan2(dx, dy)))

    return angle


def analyze_frame(frame):
    frame = cv2.resize(frame, (FRAME_WIDTH, FRAME_HEIGHT))

    results = model(frame, conf=CONFIDENCE, verbose=False)

    best_box = None
    best_keypoints = None
    best_area = 0

    for result in results:
        if result.boxes is None or result.keypoints is None:
            continue

        for i, box in enumerate(result.boxes):
            cls = int(box.cls[0])

            if cls != 0:
                continue

            x1, y1, x2, y2 = map(int, box.xyxy[0])

            w = x2 - x1
            h = y2 - y1

            if w <= 0 or h <= 0:
                continue

            area = w * h

            if area > best_area:
                best_area = area
                best_box = (x1, y1, x2, y2)
                best_keypoints = result.keypoints.xy[i].cpu().numpy()

    if best_box is None:
        return frame, "NO PERSON", 0, 0, False

    x1, y1, x2, y2 = best_box

    w = x2 - x1
    h = y2 - y1

    ratio = w / h if h > 0 else 0
    angle = 0

    if best_keypoints is not None and len(best_keypoints) >= 13:
        left_shoulder = best_keypoints[5]
        right_shoulder = best_keypoints[6]
        left_hip = best_keypoints[11]
        right_hip = best_keypoints[12]

        if (
            valid_point(left_shoulder)
            and valid_point(right_shoulder)
            and valid_point(left_hip)
            and valid_point(right_hip)
        ):
            angle = calculate_body_angle(
                left_shoulder,
                right_shoulder,
                left_hip,
                right_hip
            )

    fall_like = angle > ANGLE_THRESHOLD and ratio > RATIO_THRESHOLD

    status = "FALL-LIKE" if fall_like else "NORMAL"
    color = (0, 0, 255) if fall_like else (0, 255, 0)

    cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)

    cv2.putText(
        frame,
        f"{status} | A:{angle:.1f} R:{ratio:.2f}",
        (x1, max(30, y1 - 10)),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        color,
        2
    )

    if best_keypoints is not None:
        for p in best_keypoints:
            if valid_point(p):
                cv2.circle(frame, (int(p[0]), int(p[1])), 4, (0, 255, 255), -1)

    return frame, status, angle, ratio, fall_like


def run_dataset_test():
    results_summary = []

    for video_path, true_label in VIDEOS:
        print("\n================================")
        print(f"Đang test: {video_path}")
        print("================================")

        cap = cv2.VideoCapture(video_path)

        if not cap.isOpened():
            print("Không mở được video:", video_path)
            results_summary.append((video_path, true_label, "Error", "Sai"))
            continue

        fall_score = 0
        total_frames = 0
        person_frames = 0

        max_angle = 0
        max_ratio = 0

        while True:
            ret, frame = cap.read()

            if not ret:
                break

            total_frames += 1

            processed_frame, status, angle, ratio, fall_like = analyze_frame(frame)

            if status != "NO PERSON":
                person_frames += 1

            max_angle = max(max_angle, angle)
            max_ratio = max(max_ratio, ratio)

            if fall_like:
                fall_score += 1

            cv2.putText(
                processed_frame,
                f"{video_path} | Score: {fall_score}",
                (10, 25),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.55,
                (255, 255, 255),
                2
            )

            cv2.imshow("Dataset Test", processed_frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

        cap.release()

        pred = "Fall" if fall_score >= FALL_SCORE_THRESHOLD else "Normal"
        correct = "Đúng" if pred == true_label else "Sai"

        print(f"Tổng frame: {total_frames}")
        print(f"Frame có người: {person_frames}")
        print(f"Fall score: {fall_score}")
        print(f"Max angle: {max_angle:.2f}")
        print(f"Max ratio: {max_ratio:.2f}")
        print(f"Nhãn thật: {true_label}")
        print(f"Dự đoán: {pred}")
        print(f"Kết quả: {correct}")

        results_summary.append((video_path, true_label, pred, correct))

    cv2.destroyAllWindows()

    print("\n===== KẾT QUẢ TỔNG HỢP =====\n")

    for row in results_summary:
        print(row)

    correct_count = sum(1 for row in results_summary if row[3] == "Đúng")
    total = len(results_summary)

    print(f"\nAccuracy: {correct_count}/{total} = {correct_count / total * 100:.2f}%")


def run_camera():
    cap = cv2.VideoCapture(CAMERA_ID)

    if not cap.isOpened():
        print("Không mở được camera. Thử CAMERA_ID = 0, 1, 2.")
        return

    fall_score = 0
    fall_count = 0
    fall_previous = False

    while True:
        ret, frame = cap.read()

        if not ret:
            print("Không đọc được camera.")
            break

        processed_frame, status, angle, ratio, fall_like = analyze_frame(frame)

        if fall_like:
            fall_score += 1
        else:
            fall_score = max(0, fall_score - 1)

        final_status = "FALL DETECTED" if fall_score >= FALL_SCORE_THRESHOLD else status

        if final_status == "FALL DETECTED" and not fall_previous:
            fall_count += 1
            fall_previous = True

        if final_status != "FALL DETECTED":
            fall_previous = False

        color = (0, 0, 255) if final_status == "FALL DETECTED" else (0, 255, 0)

        cv2.rectangle(processed_frame, (15, 15), (520, 130), (20, 20, 20), -1)
        cv2.rectangle(processed_frame, (15, 15), (520, 130), (0, 255, 255), 2)

        cv2.putText(
            processed_frame,
            "YOLO POSE FALL DETECTION",
            (30, 45),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.65,
            (0, 255, 255),
            2
        )

        cv2.putText(
            processed_frame,
            f"Status: {final_status}",
            (30, 80),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            color,
            2
        )

        cv2.putText(
            processed_frame,
            f"Angle: {angle:.1f} | Ratio: {ratio:.2f} | Count: {fall_count}",
            (30, 112),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.52,
            (255, 255, 255),
            2
        )

        if final_status == "FALL DETECTED":
            h, w, _ = processed_frame.shape

            cv2.rectangle(processed_frame, (0, h - 75), (w, h), (0, 0, 180), -1)

            cv2.putText(
                processed_frame,
                "WARNING: FALL DETECTED!",
                (45, h - 28),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.85,
                (255, 255, 255),
                3
            )

        cv2.imshow("Fall Detection Realtime", processed_frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


# =========================
# RUN
# =========================

if MODE == "dataset":
    run_dataset_test()
elif MODE == "camera":
    run_camera()
else:
    print("MODE không hợp lệ. Chọn 'dataset' hoặc 'camera'.")