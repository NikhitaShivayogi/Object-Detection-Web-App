from django.shortcuts import render
from django.http import JsonResponse
import os
import base64
import json
import uuid
import cv2
import numpy as np

os.environ.setdefault("YOLO_CONFIG_DIR", os.path.join(os.getcwd(), ".ultralytics"))
os.makedirs(os.environ["YOLO_CONFIG_DIR"], exist_ok=True)

from ultralytics import YOLO

model = YOLO("yolov8n.pt")


def home_page(request):
    return render(request, "home.html")


def upload_image(request):
    if request.method == "POST":
        uploaded_file = request.FILES.get("image")
        if not uploaded_file:
            return render(request, "upload.html", {"error": "Please choose an image file."})

        uploads_dir = os.path.join(os.getcwd(), "media", "uploads")
        results_dir = os.path.join(os.getcwd(), "media", "results")
        os.makedirs(uploads_dir, exist_ok=True)
        os.makedirs(results_dir, exist_ok=True)

        file_name = f"{uuid.uuid4().hex}_{uploaded_file.name}"
        upload_path = os.path.join(uploads_dir, file_name)

        with open(upload_path, "wb+") as destination:
            for chunk in uploaded_file.chunks():
                destination.write(chunk)

        frame = cv2.imread(upload_path)
        if frame is None:
            return render(request, "upload.html", {"error": "Uploaded file is not a valid image."})

        results = model(frame, conf=0.15, verbose=False)

        detected_objects = []
        for box in results[0].boxes:
            class_id = int(box.cls)
            detected_objects.append(model.names[class_id])

        annotated = results[0].plot()
        result_name = f"result_{file_name}.jpg"
        result_path = os.path.join(results_dir, result_name)
        cv2.imwrite(result_path, annotated)

        return render(request, "result.html", {
            "uploaded_image_url": f"/media/uploads/{file_name}",
            "result_image_url": f"/media/results/{result_name}",
            "objects": sorted(set(detected_objects)),
        })

    return render(request, "upload.html")


def webcam_page(request):
    return render(request, "webcam.html")


def detect_frame(request):

    if request.method == "POST":
        try:
            if request.content_type == "application/json":
                payload = json.loads(request.body.decode("utf-8"))
                data = payload.get("frame")
            else:
                data = request.POST.get("frame")

            if not data or ";base64," not in data:
                return JsonResponse({"error": "Invalid frame payload"}, status=400)

            imgstr = data.split(";base64,", 1)[1]
            img_bytes = base64.b64decode(imgstr)
            npimg = np.frombuffer(img_bytes, dtype=np.uint8)
            frame = cv2.imdecode(npimg, cv2.IMREAD_COLOR)

            if frame is None:
                return JsonResponse({"error": "Could not decode frame"}, status=400)

        except Exception as exc:
            return JsonResponse({"error": f"Frame processing failed: {str(exc)}"}, status=400)

        results = model(frame, conf=0.15, verbose=False)

        detected_objects = []

        for box in results[0].boxes:
            class_id = int(box.cls)
            class_name = model.names[class_id]
            detected_objects.append(class_name)

        annotated_frame = results[0].plot()

        ok, buffer = cv2.imencode(".jpg", annotated_frame)
        if not ok:
            return JsonResponse({"error": "Could not encode frame"}, status=500)

        frame_base64 = base64.b64encode(buffer).decode("utf-8")

        return JsonResponse({
            "frame": frame_base64,
            "objects": sorted(set(detected_objects))
        })

    return JsonResponse({"error": "Invalid request method"}, status=400)
