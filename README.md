# 🧠 Ứng Dụng AI Trong Phát Hiện Té Ngã Thời Gian Thực Trong Thành Phố Thông Minh

![Python](https://img.shields.io/badge/Python-3.10-blue)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Pose-green)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-red)
![Flask](https://img.shields.io/badge/Flask-Web%20Application-black)

---

## 📌 Thông Tin Đề Tài

**Tên đề tài:** Ứng dụng AI trong phát hiện té ngã thời gian thực trong thành phố thông minh

👨‍🎓 **Sinh viên thực hiện:** Nguyễn Trung Hiếu

🆔 **MSSV:** 1671020110

🏫 **Lớp:** CNTT 16-01

👨‍🏫 **Giảng viên hướng dẫn:** Nguyễn Văn Nhân

---

## 📖 Giới Thiệu

Té ngã là một trong những nguyên nhân gây chấn thương nghiêm trọng đối với người cao tuổi, bệnh nhân hoặc người lao động trong môi trường làm việc. Trong nhiều trường hợp, việc phát hiện chậm có thể dẫn đến các hậu quả nguy hiểm.

Đề tài xây dựng một hệ thống phát hiện té ngã tự động bằng trí tuệ nhân tạo (AI), sử dụng mô hình YOLOv8 Pose để nhận diện cơ thể người và phân tích tư thế theo thời gian thực thông qua camera giám sát.

Hệ thống có khả năng:

* Phát hiện con người trong khung hình
* Trích xuất các điểm khớp cơ thể (Keypoints)
* Phân tích góc nghiêng cơ thể
* Xác định trạng thái té ngã
* Hiển thị cảnh báo thời gian thực
* Lưu trữ dữ liệu và nhật ký sự kiện

---

## 🎯 Mục Tiêu Đề Tài

* Xây dựng hệ thống giám sát tự động sử dụng AI
* Phát hiện té ngã theo thời gian thực
* Hỗ trợ cảnh báo nhanh khi xảy ra sự cố
* Giảm phụ thuộc vào giám sát thủ công
* Tăng tính an toàn trong môi trường thông minh

---

## ⚙️ Công Nghệ Sử Dụng

| Công nghệ   | Vai trò                       |
| ----------- | ----------------------------- |
| Python      | Ngôn ngữ lập trình chính      |
| YOLOv8 Pose | Nhận diện người và keypoints  |
| OpenCV      | Xử lý ảnh và video            |
| NumPy       | Tính toán dữ liệu             |
| Flask       | Xây dựng giao diện Web        |
| HTML/CSS/JS | Thiết kế giao diện người dùng |

---

## 🏗️ Kiến Trúc Hệ Thống

```text
Camera / Video
        │
        ▼
   OpenCV Capture
        │
        ▼
    YOLOv8 Pose
        │
        ▼
 Trích xuất Keypoints
        │
        ▼
 Phân tích tư thế
        │
        ▼
 Phát hiện té ngã
        │
 ┌──────┴──────┐
 ▼             ▼
Cảnh báo     Lưu Log
        │
        ▼
 Flask Web Interface
```

---

## 🔍 Nguyên Lý Hoạt Động

### Bước 1: Thu nhận dữ liệu

Hệ thống nhận dữ liệu từ:

* Webcam
* Camera IP
* Video có sẵn

---

### Bước 2: Nhận diện con người

Mô hình YOLOv8 Pose được sử dụng để:

* Phát hiện người
* Vẽ Bounding Box
* Trích xuất Keypoints

---

### Bước 3: Phân tích tư thế

Hệ thống sử dụng các điểm:

* Vai trái
* Vai phải
* Hông trái
* Hông phải

để xác định trục cơ thể.

---

### Bước 4: Tính góc nghiêng

Từ vị trí vai và hông:

* Tính vector cơ thể
* Tính góc nghiêng
* Xác định trạng thái đứng, ngồi hoặc nằm

---

### Bước 5: Phát hiện té ngã

Nếu:

✅ Góc nghiêng lớn

và

✅ Bounding Box có chiều rộng lớn hơn chiều cao

⇒ Hệ thống xác định trạng thái té ngã.

---

### Bước 6: Cảnh báo

Khi phát hiện té ngã:

🚨 Hiển thị thông báo:

```text
FALL DETECTED
```

🚨 Đổi màu khung nhận diện

🚨 Ghi log sự kiện

---

## 📂 Cấu Trúc Thư Mục

```text
fall-detection-yolov8
│
├── app.py
├── fall_detection_pose.py
├── test_camera.py
├── test_yolo.py
├── fall_log.txt
│
├── dataset
│   ├── fall_01.mp4
│   ├── fall_02.mp4
│   ├── normal_01.mp4
│   └── normal_02.mp4
│
├── templates
│   └── index.html
│
├── static
│   ├── style.css
│   └── script.js
│
├── yolov8n.pt
└── yolov8n-pose.pt
```

---

## 🚀 Cài Đặt

### Clone dự án

```bash
git clone https://github.com/mongkobiripface-ai/fall-detection-yolov8.git
```

### Cài thư viện

```bash
pip install flask
pip install ultralytics
pip install opencv-python
pip install numpy
```

Hoặc:

```bash
pip install -r requirements.txt
```

---

## ▶️ Chạy Chương Trình

```bash
python app.py
```

Sau đó mở trình duyệt:

```text
http://127.0.0.1:5000
```

---

## 📊 Chức Năng Chính

✅ Nhận diện người thời gian thực

✅ Phân tích tư thế cơ thể

✅ Phát hiện té ngã

✅ Cảnh báo tức thời

✅ Giao diện Web Flask

✅ Lưu lịch sử phát hiện

✅ Theo dõi số lần té ngã

---

## 📈 Kết Quả Đạt Được

* Hoạt động theo thời gian thực
* Tốc độ xử lý nhanh
* Độ chính xác tương đối cao
* Giao diện trực quan
* Dễ triển khai trên máy tính thông thường

---

## 🔮 Hướng Phát Triển

* Tăng độ chính xác bằng dữ liệu thực tế
* Hỗ trợ nhiều người trong khung hình
* Kết nối IoT gửi cảnh báo điện thoại
* Triển khai trên Cloud
* Xây dựng ứng dụng Mobile
* Tích hợp hệ thống giám sát thông minh

---

## 📚 Tài Liệu Tham Khảo

* YOLOv8 Documentation
* OpenCV Documentation
* Flask Documentation
* Python Documentation
* Kaggle Datasets
* PyImageSearch

---

## © Bản Quyền

Đồ án môn học - Công nghệ Thông tin

Nguyễn Trung Hiếu - CNTT 16-01

2025 - 2026
