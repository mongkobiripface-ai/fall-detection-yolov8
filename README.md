<div align="center">

# 🚨 HỆ THỐNG PHÁT HIỆN TÉ NGÃ THỜI GIAN THỰC BẰNG AI

### 🧠 Ứng dụng YOLOv8 Pose trong giám sát an toàn cho Thành phố thông minh

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge\&logo=python)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Pose-green?style=for-the-badge)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-red?style=for-the-badge\&logo=opencv)
![Flask](https://img.shields.io/badge/Flask-Web%20Application-black?style=for-the-badge\&logo=flask)

---

### 👨‍🎓 Sinh viên thực hiện: Nguyễn Trung Hiếu

### 🆔 MSSV: 1671020110

### 🏫 Lớp: CNTT 16-01

### 👨‍🏫 Giảng viên hướng dẫn: Nguyễn Văn Nhân

### 📅 Năm học: 2025 - 2026

</div>

---

# 📖 Giới Thiệu Đề Tài

Trong bối cảnh phát triển của các hệ thống Thành phố thông minh (Smart City), việc ứng dụng Trí tuệ nhân tạo (AI) vào giám sát và bảo vệ con người đang trở thành xu hướng quan trọng.

Té ngã là một trong những nguyên nhân hàng đầu gây chấn thương nghiêm trọng đối với:

👴 Người cao tuổi

🏥 Bệnh nhân trong bệnh viện

🏠 Người sống một mình

🏭 Công nhân làm việc trong môi trường nguy hiểm

Trong nhiều trường hợp, việc phát hiện chậm có thể dẫn đến những hậu quả nghiêm trọng.

Đề tài xây dựng hệ thống phát hiện té ngã tự động sử dụng công nghệ AI kết hợp Thị giác máy tính (Computer Vision), giúp phát hiện và cảnh báo sự cố theo thời gian thực thông qua camera giám sát.

---

# 🎯 Mục Tiêu Đề Tài

✅ Nhận diện con người từ camera hoặc video

✅ Phân tích tư thế cơ thể theo thời gian thực

✅ Phát hiện hành vi té ngã

✅ Hiển thị cảnh báo trực tiếp

✅ Lưu trữ lịch sử sự kiện

✅ Hỗ trợ xây dựng hệ thống giám sát thông minh

---

# ⚙️ Công Nghệ Sử Dụng

| Công nghệ              | Vai trò                       |
| ---------------------- | ----------------------------- |
| 🐍 Python              | Ngôn ngữ lập trình chính      |
| 👁️ YOLOv8 Pose        | Nhận diện người và keypoints  |
| 📷 OpenCV              | Xử lý ảnh và video            |
| 🌐 Flask               | Xây dựng giao diện Web        |
| 🔢 NumPy               | Tính toán dữ liệu             |
| 🎨 HTML/CSS/JavaScript | Thiết kế giao diện người dùng |

---

# 🏗️ Kiến Trúc Hệ Thống

```text
📷 Camera / Video
        │
        ▼
🖼️ OpenCV Capture
        │
        ▼
🧠 YOLOv8 Pose
        │
        ▼
📍 Trích xuất Keypoints
        │
        ▼
📐 Phân tích tư thế
        │
        ▼
🚨 Phát hiện té ngã
        │
 ┌──────┴──────┐
 ▼             ▼
🔔 Cảnh báo   📝 Ghi Log
        │
        ▼
🌐 Flask Web Interface
```

---

# 🔍 Nguyên Lý Hoạt Động

## Bước 1: Thu nhận dữ liệu

Hệ thống nhận dữ liệu đầu vào từ:

* Webcam
* Camera IP
* Video có sẵn

---

## Bước 2: Nhận diện con người

Mô hình YOLOv8 Pose được sử dụng để:

✅ Phát hiện người

✅ Vẽ Bounding Box

✅ Trích xuất các điểm khớp cơ thể (Keypoints)

---

## Bước 3: Phân tích tư thế

Hệ thống sử dụng các điểm:

* Vai trái
* Vai phải
* Hông trái
* Hông phải

để xác định hướng cơ thể và xây dựng vector biểu diễn tư thế.

---

## Bước 4: Tính toán góc nghiêng

Từ vị trí vai và hông:

📐 Tính vector cơ thể

📐 Tính góc nghiêng

📐 So sánh với ngưỡng xác định

---

## Bước 5: Phát hiện té ngã

Hệ thống kết hợp:

✅ Góc nghiêng cơ thể

✅ Tỉ lệ chiều rộng / chiều cao của Bounding Box

Nếu cơ thể ở trạng thái gần nằm ngang:

🚨 Xác định té ngã

🚨 Kích hoạt cảnh báo

---

## Bước 6: Cảnh báo và lưu dữ liệu

Khi phát hiện té ngã:

🔴 Hiển thị trạng thái:

```text
FALL DETECTED
```

🔊 Phát cảnh báo

📝 Ghi log sự kiện

📊 Tăng bộ đếm số lần phát hiện

---

# 📂 Cấu Trúc Dự Án

```text
fall-detection-yolov8
│
├── app.py
├── fall_detection_pose.py
├── test_camera.py
├── test_yolo.py
├── fall_log.txt
│
├── dataset/
│   ├── fall_01.mp4
│   ├── fall_02.mp4
│   ├── normal_01.mp4
│   ├── normal_02.mp4
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
│
├── yolov8n.pt
└── yolov8n-pose.pt
```

---

# 🚀 Cài Đặt

### Clone dự án

```bash
git clone https://github.com/mongkobiripface-ai/fall-detection-yolov8.git
```

### Cài đặt thư viện

```bash
pip install ultralytics
pip install opencv-python
pip install flask
pip install numpy
```

---

# ▶️ Chạy Chương Trình

```bash
python app.py
```

Mở trình duyệt:

```text
http://127.0.0.1:5000
```

---

# ✨ Chức Năng Chính

✅ Nhận diện người theo thời gian thực

✅ Phân tích tư thế cơ thể

✅ Phát hiện té ngã

✅ Cảnh báo trực tiếp

✅ Lưu lịch sử phát hiện

✅ Giao diện Web Flask

✅ Hỗ trợ video và camera

---

# 📈 Kết Quả Đạt Được

🎯 Hệ thống hoạt động theo thời gian thực

🎯 Tốc độ xử lý nhanh

🎯 Độ chính xác tương đối cao

🎯 Giao diện trực quan và dễ sử dụng

🎯 Có khả năng mở rộng trong tương lai

---

# 🔮 Hướng Phát Triển

🚀 Nâng cao độ chính xác bằng dữ liệu thực tế

🚀 Giảm nhầm lẫn giữa nằm nghỉ và té ngã

🚀 Hỗ trợ nhiều người trong khung hình

🚀 Kết nối IoT gửi cảnh báo qua điện thoại

🚀 Phát triển ứng dụng Mobile

🚀 Triển khai trên nền tảng Cloud

🚀 Tích hợp với hệ thống Thành phố thông minh

---

# 📚 Tài Liệu Tham Khảo

* YOLOv8 Documentation
* OpenCV Documentation
* Flask Documentation
* Python Documentation
* Kaggle Datasets
* PyImageSearch

---

<div align="center">

### ❤️ Được phát triển bởi Nguyễn Trung Hiếu

### 🎓 Đồ án Công nghệ Thông tin

### 🏫 CNTT 16-01

</div>
