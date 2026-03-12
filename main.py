"""
UniFace - Davomatni Boshqarish Tizimi
Face Recognition yordamida avtomatik davomat
"""
import sys
from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIcon, QFont
from dotenv import load_dotenv

from login_window import LoginWindow
from face_recognition_window import FaceRecognitionWindow
import config

# .env faylini yuklash
load_dotenv()


class UniFaceApp:
    """Asosiy dastur"""
    
    def __init__(self):
        self.app = QApplication(sys.argv)
        self.setup_app()
        self.login_window = None
        self.main_window = None
    
    def setup_app(self):
        """Dastur sozlamalari"""
        # App nomi va versiya
        self.app.setApplicationName("UniFace")
        self.app.setApplicationVersion("1.0.0")
        self.app.setOrganizationName("UniFace Team")
        
        # Global font
        font = QFont("Segoe UI", 10)
        self.app.setFont(font)
        
        # High DPI support
        self.app.setAttribute(Qt.ApplicationAttribute.AA_UseHighDpiPixmaps)
        
        # Style hints
        self.app.setStyle("Fusion")
    
    def show_login(self):
        """Login oynasini ko'rsatish"""
        self.login_window = LoginWindow()
        self.login_window.login_successful.connect(self.on_login_success)
        self.login_window.show()
    
    def on_login_success(self, api_client):
        """Login muvaffaqiyatli bo'lganda"""
        # Login oynasini yopish
        if self.login_window:
            self.login_window.close()
        
        # Asosiy oynani ochish
        self.main_window = FaceRecognitionWindow(api_client)
        self.main_window.show()
    
    def run(self):
        """Dasturni ishga tushirish"""
        self.show_login()
        return self.app.exec()


def main():
    """Asosiy entry point"""
    try:
        app = UniFaceApp()
        sys.exit(app.run())
    except Exception as e:
        print(f"Dasturni ishga tushirishda xatolik: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
