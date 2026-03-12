"""
Asosiy face recognition oynasi - zamonaviy dizayn
"""
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, 
    QFrame, QGraphicsDropShadowEffect, QScrollArea, QMessageBox, QProgressBar
)
from PyQt6.QtCore import Qt, QTimer, QThread, pyqtSignal, QSize
from PyQt6.QtGui import QImage, QPixmap, QFont, QColor
import cv2
import numpy as np
from datetime import datetime, time
from pathlib import Path
from typing import Optional, Dict

import config
from api_client import APIClient
from utils import (
    FaceRecognitionManager, draw_face_box, save_attendance_image, 
    get_status_color
)


class FaceDetectionThread(QThread):
    """Face detection ni alohida threadda bajarish"""
    frame_ready = pyqtSignal(np.ndarray, list)  # frame va detection results
    
    def __init__(self, face_manager: FaceRecognitionManager):
        super().__init__()
        self.face_manager = face_manager
        self.camera = None
        self.running = False
    
    def run(self):
        """Thread ni boshlash"""
        self.camera = cv2.VideoCapture(config.CAMERA_INDEX)
        self.camera.set(cv2.CAP_PROP_FRAME_WIDTH, config.CAMERA_WIDTH)
        self.camera.set(cv2.CAP_PROP_FRAME_HEIGHT, config.CAMERA_HEIGHT)
        self.camera.set(cv2.CAP_PROP_FPS, config.CAMERA_FPS)
        
        self.running = True
        
        while self.running:
            ret, frame = self.camera.read()
            
            if ret:
                # Yuzlarni aniqlash
                detections = self.face_manager.detect_faces(frame)
                
                # Signal yuborish
                self.frame_ready.emit(frame, detections)
            
        self.camera.release()
    
    def stop(self):
        """Thread ni to'xtatish"""
        self.running = False
        self.wait()


class UserCard(QFrame):
    """Foydalanuvchi kartasi"""
    def __init__(self, user_data: Dict, confidence: float):
        super().__init__()
        self.user_data = user_data
        self.confidence = confidence
        self.init_ui()
    
    def init_ui(self):
        """UI sozlash"""
        self.setStyleSheet("""
            QFrame {
                background: white;
                border-radius: 15px;
                padding: 15px;
            }
        """)
        
        # Shadow
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(15)
        shadow.setColor(QColor(0, 0, 0, 50))
        shadow.setOffset(0, 3)
        self.setGraphicsEffect(shadow)
        
        layout = QHBoxLayout(self)
        layout.setContentsMargins(15, 15, 15, 15)
        
        # Avatar
        avatar_label = QLabel("👤")
        avatar_label.setStyleSheet("""
            font-size: 50px;
            background: #E8F4FD;
            border-radius: 35px;
            padding: 10px;
        """)
        avatar_label.setFixedSize(70, 70)
        avatar_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(avatar_label)
        
        # Ma'lumotlar
        info_layout = QVBoxLayout()
        info_layout.setSpacing(5)
        
        # Ism
        name = self.user_data.get('full_name') or self.user_data.get('username', 'Noma\'lum')
        name_label = QLabel(name)
        name_label.setStyleSheet("font-size: 18px; font-weight: bold; color: #2C3E50;")
        info_layout.addWidget(name_label)
        
        # Role
        role = self.user_data.get('role', '')
        role_text = {
            'admin': 'Admin',
            'dean': 'Dekan',
            'teacher': "O'qituvchi",
            'staff': 'Xodim',
            'student': 'Talaba'
        }.get(role, role)
        
        role_label = QLabel(f"🎯 {role_text}")
        role_label.setStyleSheet("font-size: 14px; color: #7F8C8D;")
        info_layout.addWidget(role_label)
        
        # Confidence
        confidence_label = QLabel(f"✓ Ishonch: {self.confidence:.0%}")
        confidence_color = "#2ECC71" if self.confidence >= 0.8 else "#F39C12"
        confidence_label.setStyleSheet(f"font-size: 13px; color: {confidence_color}; font-weight: bold;")
        info_layout.addWidget(confidence_label)
        
        layout.addLayout(info_layout)
        layout.addStretch()
        
        # Vaqt
        time_label = QLabel(datetime.now().strftime("%H:%M:%S"))
        time_label.setStyleSheet("font-size: 16px; color: #3498DB; font-weight: bold;")
        layout.addWidget(time_label, alignment=Qt.AlignmentFlag.AlignCenter)


class FaceRecognitionWindow(QWidget):
    """Asosiy face recognition oynasi"""
    
    def __init__(self, api_client: APIClient):
        super().__init__()
        self.api_client = api_client
        self.face_manager = FaceRecognitionManager()
        self.detection_thread = None
        self.current_detections = []
        self.processed_today = set()  # Bugun qayta ishlan userlar
        self.init_ui()
        self.load_face_data()
    
    def init_ui(self):
        """UI sozlash"""
        self.setWindowTitle(config.WINDOW_TITLE)
        self.setGeometry(100, 100, 1400, 900)
        self.setStyleSheet(f"background: {config.THEME_BACKGROUND};")
        
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(20)
        
        # Chap panel - Camera
        left_panel = self.create_camera_panel()
        main_layout.addWidget(left_panel, stretch=2)
        
        # O'ng panel - Detections
        right_panel = self.create_detection_panel()
        main_layout.addWidget(right_panel, stretch=1)
    
    def create_camera_panel(self) -> QFrame:
        """Camera panelini yaratish"""
        panel = QFrame()
        panel.setStyleSheet("""
            QFrame {
                background: white;
                border-radius: 20px;
            }
        """)
        
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20)
        shadow.setColor(QColor(0, 0, 0, 30))
        shadow.setOffset(0, 5)
        panel.setGraphicsEffect(shadow)
        
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        
        # Header
        header_layout = QHBoxLayout()
        
        title = QLabel("📹 Live Camera")
        title.setStyleSheet("font-size: 24px; font-weight: bold; color: #2C3E50;")
        header_layout.addWidget(title)
        
        header_layout.addStretch()
        
        # Status indicator
        self.status_indicator = QLabel("●")
        self.status_indicator.setStyleSheet("font-size: 20px; color: #E74C3C;")
        header_layout.addWidget(self.status_indicator)
        
        self.status_label = QLabel("O'chirilgan")
        self.status_label.setStyleSheet("font-size: 14px; color: #7F8C8D;")
        header_layout.addWidget(self.status_label)
        
        layout.addLayout(header_layout)
        
        # Camera display
        self.camera_label = QLabel()
        self.camera_label.setStyleSheet("""
            background: #000000;
            border-radius: 15px;
        """)
        self.camera_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.camera_label.setMinimumSize(800, 600)
        self.camera_label.setScaledContents(False)
        layout.addWidget(self.camera_label)
        
        # Controls
        controls_layout = QHBoxLayout()
        
        self.start_button = QPushButton("▶ Boshlash")
        self.start_button.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                           stop:0 #2ECC71, stop:1 #27AE60);
                color: white;
                border: none;
                border-radius: 12px;
                padding: 15px 30px;
                font-size: 16px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                           stop:0 #3EDC81, stop:1 #37BE70);
            }
            QPushButton:disabled {
                background: #BDC3C7;
            }
        """)
        self.start_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.start_button.clicked.connect(self.start_detection)
        controls_layout.addWidget(self.start_button)
        
        self.stop_button = QPushButton("⏸ To'xtatish")
        self.stop_button.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                           stop:0 #E74C3C, stop:1 #C0392B);
                color: white;
                border: none;
                border-radius: 12px;
                padding: 15px 30px;
                font-size: 16px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                           stop:0 #F75C4C, stop:1 #D0493B);
            }
            QPushButton:disabled {
                background: #BDC3C7;
            }
        """)
        self.stop_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.stop_button.clicked.connect(self.stop_detection)
        self.stop_button.setEnabled(False)
        controls_layout.addWidget(self.stop_button)
        
        layout.addLayout(controls_layout)
        
        return panel
    
    def create_detection_panel(self) -> QFrame:
        """Detection panelini yaratish"""
        panel = QFrame()
        panel.setStyleSheet("""
            QFrame {
                background: white;
                border-radius: 20px;
            }
        """)
        
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20)
        shadow.setColor(QColor(0, 0, 0, 30))
        shadow.setOffset(0, 5)
        panel.setGraphicsEffect(shadow)
        
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        
        # Header
        header = QLabel("👥 Aniqlangan Foydalanuvchilar")
        header.setStyleSheet("font-size: 22px; font-weight: bold; color: #2C3E50;")
        layout.addWidget(header)
        
        # Statistics
        stats_frame = QFrame()
        stats_frame.setStyleSheet("""
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                       stop:0 #6C63FF, stop:1 #5A52D5);
            border-radius: 12px;
            padding: 15px;
        """)
        
        stats_layout = QVBoxLayout(stats_frame)
        
        self.total_label = QLabel("Yuklangan: 0 ta")
        self.total_label.setStyleSheet("color: white; font-size: 16px; font-weight: bold;")
        stats_layout.addWidget(self.total_label)
        
        self.detected_label = QLabel("Bugun: 0 ta")
        self.detected_label.setStyleSheet("color: white; font-size: 16px;")
        stats_layout.addWidget(self.detected_label)
        
        layout.addWidget(stats_frame)
        
        # Scroll area for detections
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("""
            QScrollArea {
                border: none;
                background: transparent;
            }
        """)
        
        self.detection_container = QWidget()
        self.detection_layout = QVBoxLayout(self.detection_container)
        self.detection_layout.setSpacing(10)
        self.detection_layout.addStretch()
        
        scroll.setWidget(self.detection_container)
        layout.addWidget(scroll)
        
        # Logout button
        logout_button = QPushButton("🚪 Chiqish")
        logout_button.setStyleSheet("""
            QPushButton {
                background: #95A5A6;
                color: white;
                border: none;
                border-radius: 12px;
                padding: 12px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: #7F8C8D;
            }
        """)
        logout_button.setCursor(Qt.CursorShape.PointingHandCursor)
        logout_button.clicked.connect(self.close)
        layout.addWidget(logout_button)
        
        return panel
    
    def load_face_data(self):
        """Face ma'lumotlarni yuklash"""
        # Progress dialog
        self.setEnabled(False)
        
        # API dan ma'lumot olish
        face_data = self.api_client.get_all_face_data()
        
        if face_data:
            # Ma'lumotlarni yuklash
            count = self.face_manager.load_face_data_from_api(face_data)
            self.total_label.setText(f"Yuklangan: {count} ta")
            
            # Local faylga ham saqlash
            for data in face_data:
                try:
                    user = data.get('user', {})
                    user_id = user.get('id')
                    image_url = data.get('face_image', {}).get('image')
                    
                    if user_id and image_url:
                        user_folder = config.FACE_DATA_DIR / str(user_id)
                        image_path = user_folder / f"face_{user_id}.jpg"
                        
                        # Rasmni yuklash
                        if not image_path.exists():
                            self.api_client.download_face_image(image_url, image_path)
                        
                        # User info saqlash
                        user_info_path = user_folder / "user_info.json"
                        if not user_info_path.exists():
                            import json
                            with open(user_info_path, 'w', encoding='utf-8') as f:
                                json.dump({
                                    'user_id': user_id,
                                    'username': user.get('username'),
                                    'full_name': f"{user.get('first_name', '')} {user.get('last_name', '')}".strip(),
                                    'role': user.get('role')
                                }, f, ensure_ascii=False, indent=2)
                except Exception as e:
                    print(f"Ma'lumot saqlashda xatolik: {e}")
        else:
            QMessageBox.warning(self, "Xatolik", 
                              "Face ma'lumotlarni yuklashda xatolik yuz berdi!")
        
        self.setEnabled(True)
    
    def start_detection(self):
        """Face detection ni boshlash"""
        if not self.detection_thread:
            self.detection_thread = FaceDetectionThread(self.face_manager)
            self.detection_thread.frame_ready.connect(self.update_frame)
            self.detection_thread.start()
            
            self.start_button.setEnabled(False)
            self.stop_button.setEnabled(True)
            self.status_indicator.setStyleSheet("font-size: 20px; color: #2ECC71;")
            self.status_label.setText("Faol")
    
    def stop_detection(self):
        """Face detection ni to'xtatish"""
        if self.detection_thread:
            self.detection_thread.stop()
            self.detection_thread = None
            
            self.start_button.setEnabled(True)
            self.stop_button.setEnabled(False)
            self.status_indicator.setStyleSheet("font-size: 20px; color: #E74C3C;")
            self.status_label.setText("O'chirilgan")
            self.camera_label.clear()
    
    def update_frame(self, frame: np.ndarray, detections: list):
        """Kadrni yangilash va detection ko'rsatish"""
        # Detect qilingan yuzlarni chizish
        for detection in detections:
            location = detection['location']
            name = detection['name']
            confidence = detection['confidence']
            user_data = detection['user_data']
            
            if user_data and confidence >= config.MIN_DETECTION_CONFIDENCE:
                color_bgr = get_status_color(confidence)
                draw_face_box(frame, location, name, confidence, color_bgr)
                
                # Attendance yuborish
                user_id = user_data['user_id']
                today_key = f"{user_id}_{datetime.now().date()}"
                
                if today_key not in self.processed_today:
                    self.send_attendance(user_data, frame, confidence)
                    self.processed_today.add(today_key)
                    
                    # Detection panel ga qo'shish
                    self.add_detection_card(user_data, confidence)
        
        # Frame ni Qt pixmap ga o'tkazish
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        h, w, ch = rgb_frame.shape
        bytes_per_line = ch * w
        qt_image = QImage(rgb_frame.data, w, h, bytes_per_line, QImage.Format.Format_RGB888)
        
        # Pixmap ni scale qilish
        pixmap = QPixmap.fromImage(qt_image)
        scaled_pixmap = pixmap.scaled(
            self.camera_label.size(), 
            Qt.AspectRatioMode.KeepAspectRatio, 
            Qt.TransformationMode.SmoothTransformation
        )
        
        self.camera_label.setPixmap(scaled_pixmap)
    
    def send_attendance(self, user_data: Dict, frame: np.ndarray, confidence: float):
        """Davomatni backendga yuborish"""
        try:
            user_id = user_data['user_id']
            
            # Rasmni saqlash
            image_path = save_attendance_image(frame, user_id, "check_in")
            
            # Backend ga yuborish
            current_time = datetime.now().time()
            late_time = time.fromisoformat(config.LATE_TIME_THRESHOLD)
            
            status = 'late' if current_time > late_time else 'present'
            
            success, message = self.api_client.send_attendance(
                user_id=user_id,
                status=status,
                check_in_image_path=image_path,
                confidence=confidence,
                notes=f"Avtomatik aniqlandi - {datetime.now().strftime('%H:%M:%S')}"
            )
            
            if not success:
                print(f"Attendance yuborishda xatolik: {message}")
        
        except Exception as e:
            print(f"Attendance yuborishda xatolik: {e}")
    
    def add_detection_card(self, user_data: Dict, confidence: float):
        """Detection kartasini qo'shish"""
        card = UserCard(user_data, confidence)
        
        # Eng yuqoriga qo'shish
        self.detection_layout.insertWidget(0, card)
        
        # Statistikani yangilash
        count = len(self.processed_today)
        self.detected_label.setText(f"Bugun: {count} ta")
    
    def closeEvent(self, event):
        """Oynani yopishdan oldin"""
        if self.detection_thread:
            self.detection_thread.stop()
        event.accept()
