import cv2

camera_ids = [0, 1, 2, 3, 4]
backends = [
    ("DEFAULT", None),
    ("MSMF", cv2.CAP_MSMF),
    ("DSHOW", cv2.CAP_DSHOW),
]

for cam_id in camera_ids:
    for name, backend in backends:
        print(f"Thu Camera {cam_id} voi backend {name}")

        if backend is None:
            cap = cv2.VideoCapture(cam_id)
        else:
            cap = cv2.VideoCapture(cam_id, backend)

        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        cap.set(cv2.CAP_PROP_FPS, 30)
        cap.set(cv2.CAP_PROP_CONVERT_RGB, 1)
        cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*"MJPG"))

        if not cap.isOpened():
            print(f"Camera {cam_id} - {name}: khong mo duoc")
            cap.release()
            continue

        ret, frame = cap.read()

        if ret:
            print(f"Camera {cam_id} - {name}: OK")
            cv2.putText(
                frame,
                f"Camera {cam_id} - {name}",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )
            cv2.imshow(f"Camera {cam_id} - {name}", frame)
        else:
            print(f"Camera {cam_id} - {name}: mo duoc nhung khong co hinh")

        cap.release()

print("Nhan phim bat ky de thoat")
cv2.waitKey(0)
cv2.destroyAllWindows()