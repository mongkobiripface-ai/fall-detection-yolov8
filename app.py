from flask import Flask, render_template, Response, jsonify, request
import cv2
import numpy as np
from ultralytics import YOLO
import webbrowser
import threading
import time
import datetime
import winsound

app = Flask(__name__)

MODEL_PATH = "yolov8n-pose.pt"
DROIDCAM_URL = "http://172.16.67.69:4747/video"

MODE = "camera"
VIDEO_PATH = "dataset/normal_01.mp4"

FRAME_WIDTH = 800
FRAME_HEIGHT = 600

model = YOLO(MODEL_PATH)

status_data = {
    "status": "WAITING",
    "camera": "Not started",
    "angle": 0,
    "ratio": 0,
    "fall_count": 0,
    "fps": 0,
    "last_alert": "None",
    "mode": MODE,
    "video": VIDEO_PATH
}

fall_previous = False
previous_center_y = None
fall_frames = 0


def save_log(message):
    time_now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("fall_log.txt", "a", encoding="utf-8") as f:
        f.write(f"[{time_now}] {message}\n")


def valid_point(p):
    return p[0] > 0 and p[1] > 0


def analyze_pose(keypoints, box):
    try:
        left_shoulder = keypoints[5]
        right_shoulder = keypoints[6]
        left_hip = keypoints[11]
        right_hip = keypoints[12]

        if not (
            valid_point(left_shoulder)
            and valid_point(right_shoulder)
            and valid_point(left_hip)
            and valid_point(right_hip)
        ):
            return False, 0, 0, 0

        shoulder_mid = np.array([
            (left_shoulder[0] + right_shoulder[0]) / 2,
            (left_shoulder[1] + right_shoulder[1]) / 2
        ])

        hip_mid = np.array([
            (left_hip[0] + right_hip[0]) / 2,
            (left_hip[1] + right_hip[1]) / 2
        ])

        dx = abs(shoulder_mid[0] - hip_mid[0])
        dy = abs(shoulder_mid[1] - hip_mid[1])

        angle = np.degrees(np.arctan2(dy, dx))

        x1, y1, x2, y2 = box
        box_width = x2 - x1
        box_height = y2 - y1

        ratio = box_width / (box_height + 1)
        center_y = (y1 + y2) / 2

        lying = angle < 15 and ratio > 3

        return lying, round(float(angle), 2), round(float(ratio), 2), center_y

    except Exception:
        return False, 0, 0, 0


def make_error_frame(text):
    frame = np.zeros((FRAME_HEIGHT, FRAME_WIDTH, 3), dtype=np.uint8)

    cv2.putText(
        frame,
        text,
        (90, 300),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.1,
        (0, 0, 255),
        3
    )

    ret, buffer = cv2.imencode(".jpg", frame)

    return (
        b"--frame\r\n"
        b"Content-Type: image/jpeg\r\n\r\n"
        + buffer.tobytes()
        + b"\r\n"
    )


def open_source():
    global MODE, VIDEO_PATH

    if MODE == "camera":
        status_data["camera"] = "DroidCam iPhone"
        print("OPEN CAMERA:", DROIDCAM_URL)
        return cv2.VideoCapture(DROIDCAM_URL)

    status_data["camera"] = "Dataset Video"
    status_data["video"] = VIDEO_PATH
    print("OPEN VIDEO:", VIDEO_PATH)
    return cv2.VideoCapture(VIDEO_PATH)


def generate_frames():
    global MODE, VIDEO_PATH, fall_previous
    global previous_center_y, fall_frames

    while True:
        cap = open_source()

        if not cap.isOpened():
            yield make_error_frame("SOURCE NOT FOUND")
            cap.release()
            time.sleep(1)
            continue

        previous_center_y = None
        fall_frames = 0

        while True:
            start_time = time.time()

            success, frame = cap.read()

            if not success:
                if MODE == "video":
                    cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
                    previous_center_y = None
                    fall_frames = 0
                    continue
                break

            if MODE == "camera":
                frame = cv2.rotate(frame, cv2.ROTATE_90_CLOCKWISE)

            frame = cv2.resize(frame, (FRAME_WIDTH, FRAME_HEIGHT))

            results = model(frame, verbose=False)

            annotated = frame.copy()

            final_status = "NO PERSON"
            final_angle = 0
            final_ratio = 0
            fall_detected = False

            for result in results:
                annotated = result.plot()

                if result.boxes is None or result.keypoints is None:
                    continue

                boxes = result.boxes.xyxy.cpu().numpy()
                keypoints = result.keypoints.xy.cpu().numpy()

                for i, kp in enumerate(keypoints):
                    box = boxes[i]

                    lying, angle, ratio, center_y = analyze_pose(kp, box)

                    final_angle = angle
                    final_ratio = ratio

                    motion_detected = False

                    if previous_center_y is not None:
                        drop_distance = center_y - previous_center_y

                        if drop_distance > 20:
                            motion_detected = True

                    previous_center_y = center_y

                    if lying:
                        fall_frames += 1
                    else:
                        fall_frames = max(0, fall_frames - 1)

                    if fall_frames >= 8:
                        fall_detected = True
                        final_status = "FALL DETECTED"
                    else:
                        final_status = "NORMAL"

                    break
            status_data["angle"] = final_angle
            status_data["ratio"] = final_ratio

            if fall_detected:
                status_data["status"] = "FALL DETECTED"

                if not fall_previous:
                    status_data["fall_count"] += 1
                    status_data["last_alert"] = datetime.datetime.now().strftime("%H:%M:%S")

                    save_log("Phat hien te nga")

                    try:
                        winsound.Beep(1000, 500)
                    except Exception:
                        pass

                    fall_previous = True

                cv2.rectangle(
                    annotated,
                    (0, FRAME_HEIGHT - 90),
                    (FRAME_WIDTH, FRAME_HEIGHT),
                    (0, 0, 180),
                    -1
                )

                cv2.putText(
                    annotated,
                    "WARNING: FALL DETECTED!",
                    (100, FRAME_HEIGHT - 35),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1.1,
                    (255, 255, 255),
                    3
                )

            else:
                status_data["status"] = final_status
                fall_previous = False

            end_time = time.time()
            fps = 1 / (end_time - start_time + 0.0001)
            status_data["fps"] = round(fps, 1)

            cv2.putText(
                annotated,
                f"Angle: {final_angle}",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 255, 255),
                2
            )

            cv2.putText(
                annotated,
                f"Ratio: {final_ratio}",
                (20, 75),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 255, 255),
                2
            )

            cv2.putText(
                annotated,
                f"FPS: {status_data['fps']}",
                (20, 110),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 255, 255),
                2
            )

            ret, buffer = cv2.imencode(".jpg", annotated)

            if not ret:
                continue

            yield (
                b"--frame\r\n"
                b"Content-Type: image/jpeg\r\n\r\n"
                + buffer.tobytes()
                + b"\r\n"
            )

        cap.release()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/video_feed")
def video_feed():
    return Response(
        generate_frames(),
        mimetype="multipart/x-mixed-replace; boundary=frame"
    )


@app.route("/status")
def status():
    return jsonify(status_data)


@app.route("/set_mode", methods=["POST"])
def set_mode():
    global MODE, VIDEO_PATH, fall_previous
    global previous_center_y, fall_frames

    data = request.json

    MODE = data.get("mode", "camera")
    VIDEO_PATH = data.get("video", VIDEO_PATH)

    status_data["mode"] = MODE
    status_data["video"] = VIDEO_PATH
    status_data["status"] = "WAITING"
    status_data["angle"] = 0
    status_data["ratio"] = 0
    status_data["fps"] = 0

    fall_previous = False
    previous_center_y = None
    fall_frames = 0

    print("MODE:", MODE)
    print("VIDEO:", VIDEO_PATH)

    return jsonify({
        "success": True,
        "mode": MODE,
        "video": VIDEO_PATH
    })


if __name__ == "__main__":

    def open_browser():
        webbrowser.open_new_tab("http://127.0.0.1:5000")

    threading.Timer(3.0, open_browser).start()

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False,
        use_reloader=False,
        threaded=True
    )