"""
Login oynasi - zamonaviy dizayn
"""
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QLineEdit, QPushButton, QFrame, QGraphicsDropShadowEffect
)
from PyQt6.QtCore import Qt, pyqtSignal, QSize, QPropertyAnimation, QEasingCurve
from PyQt6.QtGui import QFont, QColor, QPalette, QIcon, QPixmap, QPainter
from api_client import APIClient
import config


class ModernLineEdit(QLineEdit):
    """Zamonaviy input field"""
    def __init__(self, placeholder="", is_password=False):
        super().__init__()
        self.setPlaceholderText(placeholder)
        if is_password:
            self.setEchoMode(QLineEdit.EchoMode.Password)
        
        self.setStyleSheet("""
            QLineEdit {
                padding: 15px 20px;
                border: 2px solid #E0E0E0;
                border-radius: 12px;
                background-color: white;
                font-size: 15px;
                color: #2C3E50;
            }
            QLineEdit:focus {
                border: 2px solid #6C63FF;
                background-color: #FAFBFC;
            }
            QLineEdit:hover {
                border: 2px solid #B0B0B0;
            }
        """)
        self.setMinimumHeight(50)


class ModernButton(QPushButton):
    """Zamonaviy tugma"""
    def __init__(self, text, primary=True):
        super().__init__(text)
        
        if primary:
            style = """
                QPushButton {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                                stop:0 #6C63FF, stop:1 #5A52D5);
                    color: white;
                    border: none;
                    border-radius: 12px;
                    padding: 15px 30px;
                    font-size: 16px;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                                stop:0 #7C73FF, stop:1 #6A62E5);
                }
                QPushButton:pressed {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                                stop:0 #5C53EF, stop:1 #4A42C5);
                }
                QPushButton:disabled {
                    background: #CCCCCC;
                    color: #666666;
                }
            """
        else:
            style = """
                QPushButton {
                    background: white;
                    color: #6C63FF;
                    border: 2px solid #6C63FF;
                    border-radius: 12px;
                    padding: 15px 30px;
                    font-size: 16px;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background: #F5F4FF;
                }
                QPushButton:pressed {
                    background: #E5E4FF;
                }
            """
        
        self.setStyleSheet(style)
        self.setMinimumHeight(50)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        
        # Shadow effect
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20)
        shadow.setColor(QColor(0, 0, 0, 60))
        shadow.setOffset(0, 4)
        self.setGraphicsEffect(shadow)


class LoginWindow(QWidget):
    """Login oynasi"""
    login_successful = pyqtSignal(object)  # APIClient obyektini yuboradi
    
    def __init__(self):
        super().__init__()
        self.api_client = APIClient()
        self.init_ui()
    
    def init_ui(self):
        """UI ni sozlash"""
        self.setWindowTitle(config.WINDOW_TITLE)
        self.setFixedSize(500, 700)
        self.setStyleSheet(f"""
            QWidget {{
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                           stop:0 #667EEA, stop:1 #764BA2);
            }}
        """)
        
        # Markaziy layout
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(40, 40, 40, 40)
        main_layout.setSpacing(20)
        
        # Logo va title
        logo_layout = QVBoxLayout()
        logo_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        logo_layout.setSpacing(15)
        
        # Icon/Logo
        logo_label = QLabel("🎓")
        logo_label.setStyleSheet("""
            font-size: 80px;
            background: white;
            border-radius: 50px;
            padding: 20px;
        """)
        logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        logo_label.setFixedSize(120, 120)
        logo_layout.addWidget(logo_label, alignment=Qt.AlignmentFlag.AlignCenter)
        
        # Title
        title_label = QLabel("UniFace")
        title_label.setStyleSheet("""
            color: white;
            font-size: 42px;
            font-weight: bold;
            font-family: 'Segoe UI', Arial;
        """)
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        logo_layout.addWidget(title_label)
        
        # Subtitle
        subtitle_label = QLabel("Davomatni Boshqarish Tizimi")
        subtitle_label.setStyleSheet("""
            color: rgba(255, 255, 255, 0.9);
            font-size: 16px;
            font-family: 'Segoe UI', Arial;
        """)
        subtitle_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        logo_layout.addWidget(subtitle_label)
        
        main_layout.addLayout(logo_layout)
        main_layout.addSpacing(20)
        
        # Login form container
        form_frame = QFrame()
        form_frame.setStyleSheet("""
            QFrame {
                background: white;
                border-radius: 20px;
            }
        """)
        
        # Shadow effect for form
        form_shadow = QGraphicsDropShadowEffect()
        form_shadow.setBlurRadius(30)
        form_shadow.setColor(QColor(0, 0, 0, 100))
        form_shadow.setOffset(0, 10)
        form_frame.setGraphicsEffect(form_shadow)
        
        form_layout = QVBoxLayout(form_frame)
        form_layout.setContentsMargins(30, 40, 30, 40)
        form_layout.setSpacing(20)
        
        # Form title
        form_title = QLabel("Tizimga Kirish")
        form_title.setStyleSheet("""
            color: #2C3E50;
            font-size: 24px;
            font-weight: bold;
        """)
        form_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        form_layout.addWidget(form_title)
        
        form_layout.addSpacing(10)
        
        # Username input
        username_label = QLabel("👤 Foydalanuvchi nomi")
        username_label.setStyleSheet("color: #7F8C8D; font-size: 13px; font-weight: bold;")
        form_layout.addWidget(username_label)
        
        self.username_input = ModernLineEdit("Foydalanuvchi nomini kiriting")
        form_layout.addWidget(self.username_input)
        
        form_layout.addSpacing(10)
        
        # Password input
        password_label = QLabel("🔒 Parol")
        password_label.setStyleSheet("color: #7F8C8D; font-size: 13px; font-weight: bold;")
        form_layout.addWidget(password_label)
        
        self.password_input = ModernLineEdit("Parolni kiriting", is_password=True)
        self.password_input.returnPressed.connect(self.handle_login)
        form_layout.addWidget(self.password_input)
        
        form_layout.addSpacing(10)
        
        # Error message label
        self.error_label = QLabel("")
        self.error_label.setStyleSheet("""
            color: #E74C3C;
            font-size: 13px;
            padding: 10px;
            background: #FADBD8;
            border-radius: 8px;
        """)
        self.error_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.error_label.setWordWrap(True)
        self.error_label.hide()
        form_layout.addWidget(self.error_label)
        
        # Login button
        self.login_button = ModernButton("Kirish", primary=True)
        self.login_button.clicked.connect(self.handle_login)
        form_layout.addWidget(self.login_button)
        
        main_layout.addWidget(form_frame)
        main_layout.addStretch()
        
        # Footer
        footer_label = QLabel("© 2026 UniFace. Barcha huquqlar himoyalangan.")
        footer_label.setStyleSheet("""
            color: rgba(255, 255, 255, 0.7);
            font-size: 12px;
        """)
        footer_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(footer_label)
        
        self.setLayout(main_layout)
    
    def handle_login(self):
        """Login tugmasi bosilganda"""
        username = self.username_input.text().strip()
        password = self.password_input.text().strip()
        
        if not username or not password:
            self.show_error("Iltimos, barcha maydonlarni to'ldiring")
            return
        
        # Tugmani o'chirish va loading ko'rsatish
        self.login_button.setEnabled(False)
        self.login_button.setText("Yuklanmoqda...")
        self.error_label.hide()
        
        # Login qilish
        success, message = self.api_client.login(username, password)
        
        if success:
            self.login_successful.emit(self.api_client)
            self.close()
        else:
            self.show_error(message)
            self.login_button.setEnabled(True)
            self.login_button.setText("Kirish")
    
    def show_error(self, message: str):
        """Xatolik xabarini ko'rsatish"""
        self.error_label.setText(f"❌ {message}")
        self.error_label.show()
        
        # Shake animation
        self.shake_widget(self.error_label)
    
    def shake_widget(self, widget):
        """Widget ni silkitish animatsiyasi"""
        animation = QPropertyAnimation(widget, b"pos")
        animation.setDuration(500)
        animation.setEasingCurve(QEasingCurve.Type.InOutBounce)
        
        pos = widget.pos()
        animation.setStartValue(pos)
        animation.setKeyValueAt(0.25, pos + QSize(10, 0).toPoint())
        animation.setKeyValueAt(0.50, pos - QSize(10, 0).toPoint())
        animation.setKeyValueAt(0.75, pos + QSize(5, 0).toPoint())
        animation.setEndValue(pos)
        
        animation.start()
