# Object Detection Web App (Django + YOLOv8)

This project is a **Django web application** that performs **real-time object detection** using a **YOLOv8** model. It provides both:

- **Webcam live detection** (stream camera frames to the server, run inference, and show results in the browser)
- **Image upload detection** (upload an image file and see detected objects)

---

## 🧠 What is YOLOv8 and Why It Matters

**YOLOv8** (You Only Look Once, version 8) is a modern, fast, and accurate object detection model from Ultralytics.

### Key benefits:
- ✅ **Real-time performance**: Designed to run quickly on CPU and GPU.
- ✅ **One-stage detector**: Predicts bounding boxes and class labels in a single pass.
- ✅ **Strong accuracy**: Great tradeoff between speed and accuracy.
- ✅ **Easy to integrate**: Comes with a simple Python API (via `ultralytics`).

In this project, a pre-trained YOLOv8 weight file (`yolov8n.pt`) is used to detect objects in webcam frames and uploaded images.

---

## 🚀 Project Structure (High Level)

```
object_detection_project/
├─ detection/                # Django app containing views, templates, static UI
│  ├─ templates/             # HTML templates (home, upload, webcam, result)
│  ├─ views.py               # Inference endpoints (image, frame detection)
│  └─ ...
├─ object_detection_project/ # Django project settings + URLs
├─ yolov8n.pt                # YOLOv8 model weights
├─ manage.py                 # Django CLI entrypoint
└─ db.sqlite3                # SQLite database file (Django default)
```

---

## 🧩 Prerequisites

Make sure you have the following installed:

- Python 3.10+ (recommended)
- `pip` (Python package manager)

> Tip: Create and activate a virtual environment (venv) before installing dependencies.

---

## ✅ Setup & Run (Step-by-step)

### 1) Create & activate a virtual environment

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
```

### 2) Install dependencies

```bash
pip install -r requirements.txt
```

> If `requirements.txt` is missing, you can install the core requirements directly:
>
> ```bash
> pip install django ultralytics opencv-python-headless pillow
> ```

### 3) Run database migrations

```bash
python manage.py migrate
```

### 4) Start the Django development server

```bash
python manage.py runserver
```

### 5) Open in your browser

Visit:

- `http://127.0.0.1:8000/` → Home page
- `http://127.0.0.1:8000/webcam/` → Live webcam detection
- `http://127.0.0.1:8000/upload/` → Upload an image for detection

---

## 🧪 How It Works (High Level)

### 1) Webcam Detection

1. Browser captures frames from your webcam using the WebRTC API.
2. Frames are encoded to JPEG and sent to the server via a POST request (`/detect_frame/`).
3. Server loads YOLOv8 model once and runs inference on each frame.
4. Response includes a base64-encoded image with bounding boxes + list of detected objects.
5. Browser updates the UI (detection overlay + object list).

### 2) Image Upload Detection

1. User uploads an image via the form.
2. Server runs YOLOv8 inference on the uploaded image.
3. Server shows the resulting image with bounding boxes and detected object names.

---

## 📝 Customizing the Model

By default, this project uses the `yolov8n.pt` file (the **nano** model) for fast inference.

If you want higher accuracy (at a cost of speed), you can replace it with other YOLOv8 weights:

- `yolov8n.pt` — nano (fastest, smallest)
- `yolov8s.pt` — small
- `yolov8m.pt` — medium
- `yolov8l.pt` — large
- `yolov8x.pt` — extra-large (most accurate, slowest)

To swap:
1. Download the desired weight file from Ultralytics.
2. Place it in the project root (next to `manage.py`).
3. Update any code that explicitly loads `yolov8n.pt` (usually in `detection/views.py`).

---

## 🚀 Tips for Best Results

- For fastest performance, use a GPU; Ultralytics/YOLOv8 automatically uses available CUDA.
- If running on CPU only, try `yolov8n.pt` (nano) for smoothest performance.
- Ensure good lighting and a clear camera view for accurate detections.

---

## 🧰 Troubleshooting

### Webcam doesn’t start
- Ensure your browser has permission to access the webcam.
- If multiple camera devices exist, select the right one via browser settings.

### Model errors (e.g., missing weights)
- Make sure `yolov8n.pt` exists in the project root.
- If you changed the model name, update the path in `detection/views.py`.

---

## 📦 Project Enhancements (Optional Ideas)

- Add a **confidence threshold slider** to control which detections are shown.
- Add **multi-class filtering** to only show certain object types.
- Add **video recording** and download option.
- Add **camera selection dropdown** for multiple webcams.

---

## 🧩 Notes

- This project is designed as a demo / proof-of-concept for real-time object detection using YOLOv8.
- It is not optimized for production; for deployment, consider using Docker and securing the endpoints.

---

If you need help extending the project (e.g., adding new model layers, deploying to cloud, or making the UI mobile-friendly), just ask! 
