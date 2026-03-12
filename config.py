"""
Konfiguratsiya sozlamalari
"""
import os
from pathlib import Path

# Base directories
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
FACE_DATA_DIR = DATA_DIR / "faces"
ATTENDANCE_IMAGES_DIR = DATA_DIR / "attendance_images"

# Yo'llarni yaratish
DATA_DIR.mkdir(exist_ok=True)
FACE_DATA_DIR.mkdir(exist_ok=True)
ATTENDANCE_IMAGES_DIR.mkdir(exist_ok=True)

# Backend API sozlamalari
API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000/api")
API_TIMEOUT = 30

# Face recognition sozlamalari (DeepFace)
FACE_DETECTION_BACKEND = "retinaface"  # opencv, ssd, dlib, mtcnn, retinaface, mediapipe
FACE_RECOGNITION_MODEL = "Facenet512"  # VGG-Face, Facenet, Facenet512, OpenFace, DeepFace, DeepID, ArcFace, Dlib, SFace
FACE_DISTANCE_METRIC = "cosine"  # cosine, euclidean, euclidean_l2
MIN_DETECTION_CONFIDENCE = 0.4  # Minimal ishonch darajasi (threshold)
VERIFICATION_THRESHOLD = 0.4  # Yuz taqqoslash uchun threshold

# Camera sozlamalari
CAMERA_INDEX = 0
CAMERA_WIDTH = 1280
CAMERA_HEIGHT = 720
CAMERA_FPS = 30

# UI sozlamalari
WINDOW_TITLE = "UniFace - Davomatni Boshqarish Tizimi"
THEME_PRIMARY_COLOR = "#6C63FF"
THEME_SECONDARY_COLOR = "#3F3D56"
THEME_SUCCESS_COLOR = "#2ECC71"
THEME_WARNING_COLOR = "#F39C12"
THEME_DANGER_COLOR = "#E74C3C"
THEME_BACKGROUND = "#F5F6FA"

# Check-in/Check-out vaqt sozlamalari
LATE_TIME_THRESHOLD = "09:00:00"  # 9:00 dan keyin kech qolgan
WORK_START_TIME = "08:30:00"
WORK_END_TIME = "17:30:00"

# Rasmlarni saqlash sozlamalari
SAVE_ATTENDANCE_IMAGES = True
IMAGE_QUALITY = 95  # JPEG sifatligi (0-100)
