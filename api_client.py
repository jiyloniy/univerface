"""
Backend API bilan ishlash uchun client
"""
import requests
import json
from datetime import datetime
from typing import Optional, Dict, List, Tuple
from pathlib import Path
import config


class APIClient:
    def __init__(self, base_url: str = None):
        self.base_url = base_url or config.API_BASE_URL
        self.token = None
        self.admin_user = None
        self.session = requests.Session()
        self.session.headers.update({
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        })
    
    def login(self, username: str, password: str) -> Tuple[bool, str]:
        """
        Login qilish va token olish
        Returns: (success: bool, message: str)
        """
        try:
            response = self.session.post(
                f"{self.base_url}/auth/login/",
                json={'username': username, 'password': password},
                timeout=config.API_TIMEOUT
            )
            
            if response.status_code == 200:
                data = response.json()
                self.token = data.get('token') or data.get('access')
                self.admin_user = data.get('user')
                
                # Token bilan header yangilash
                self.session.headers.update({
                    'Authorization': f'Bearer {self.token}'
                })
                
                return True, "Muvaffaqiyatli kirildi"
            else:
                return False, response.json().get('detail', 'Login xato')
                
        except requests.exceptions.RequestException as e:
            return False, f"Serverga ulanishda xatolik: {str(e)}"
    
    def get_all_face_data(self) -> Optional[List[Dict]]:
        """
        Barcha foydalanuvchilarning face encoding ma'lumotlarini olish
        """
        try:
            response = self.session.get(
                f"{self.base_url}/face-data/",
                timeout=config.API_TIMEOUT
            )
            
            if response.status_code == 200:
                return response.json()
            return None
            
        except requests.exceptions.RequestException as e:
            print(f"Face ma'lumotlarini olishda xatolik: {e}")
            return None
    
    def download_face_image(self, image_url: str, save_path: Path) -> bool:
        """
        Face rasmni yuklab olish
        """
        try:
            # Agar URL nisbiy bo'lsa, to'liq URL yasash
            if not image_url.startswith('http'):
                # Base URL dan schemeni olish
                base = self.base_url.replace('/api', '')
                image_url = f"{base}{image_url}"
            
            response = self.session.get(image_url, timeout=config.API_TIMEOUT, stream=True)
            
            if response.status_code == 200:
                save_path.parent.mkdir(parents=True, exist_ok=True)
                with open(save_path, 'wb') as f:
                    for chunk in response.iter_content(chunk_size=8192):
                        f.write(chunk)
                return True
            return False
            
        except requests.exceptions.RequestException as e:
            print(f"Rasmni yuklashda xatolik: {e}")
            return False
    
    def send_attendance(
        self, 
        user_id: int, 
        status: str = 'present',
        check_in_image_path: Optional[Path] = None,
        check_out_image_path: Optional[Path] = None,
        confidence: float = 0.0,
        notes: str = ""
    ) -> Tuple[bool, str]:
        """
        Davomat ma'lumotlarini yuborish
        """
        try:
            data = {
                'user': user_id,
                'admin': self.admin_user.get('id') if self.admin_user else None,
                'status': status,
                'detection_confidence': confidence,
                'notes': notes
            }
            
            # Agar check_in qilinayotgan bo'lsa
            if status in ['present', 'late']:
                data['check_in_time'] = datetime.now().isoformat()
            
            # Agar check_out qilinayotgan bo'lsa
            if status == 'left':
                data['check_out_time'] = datetime.now().isoformat()
            
            files = {}
            
            # Rasmlarni qo'shish
            if check_in_image_path and check_in_image_path.exists():
                files['check_in_image'] = open(check_in_image_path, 'rb')
            
            if check_out_image_path and check_out_image_path.exists():
                files['check_out_image'] = open(check_out_image_path, 'rb')
            
            # Agar fayllar bo'lsa, multipart/form-data ishlatish
            if files:
                # Content-Type ni o'chirish (requests avtomatik qo'yadi)
                headers = {'Authorization': self.session.headers['Authorization']}
                
                response = requests.post(
                    f"{self.base_url}/attendance/",
                    data=data,
                    files=files,
                    headers=headers,
                    timeout=config.API_TIMEOUT
                )
                
                # Fayllarni yopish
                for f in files.values():
                    f.close()
            else:
                response = self.session.post(
                    f"{self.base_url}/attendance/",
                    json=data,
                    timeout=config.API_TIMEOUT
                )
            
            if response.status_code in [200, 201]:
                return True, "Davomat muvaffaqiyatli saqlandi"
            else:
                error_msg = response.json().get('detail', 'Xatolik yuz berdi')
                return False, error_msg
                
        except requests.exceptions.RequestException as e:
            return False, f"Serverga ulanishda xatolik: {str(e)}"
        except Exception as e:
            return False, f"Xatolik: {str(e)}"
    
    def get_user_info(self, user_id: int) -> Optional[Dict]:
        """
        Foydalanuvchi ma'lumotlarini olish
        """
        try:
            response = self.session.get(
                f"{self.base_url}/users/{user_id}/",
                timeout=config.API_TIMEOUT
            )
            
            if response.status_code == 200:
                return response.json()
            return None
            
        except requests.exceptions.RequestException as e:
            print(f"Foydalanuvchi ma'lumotlarini olishda xatolik: {e}")
            return None
    
    def update_face_encoding(self, face_image_id: int, encoding_data: str) -> bool:
        """
        Face encoding ma'lumotlarini yangilash
        """
        try:
            response = self.session.patch(
                f"{self.base_url}/face-images/{face_image_id}/",
                json={'encoding': encoding_data},
                timeout=config.API_TIMEOUT
            )
            
            return response.status_code in [200, 204]
            
        except requests.exceptions.RequestException as e:
            print(f"Encoding yangilashda xatolik: {e}")
            return False
    
    def logout(self):
        """Logout"""
        self.token = None
        self.admin_user = None
        if 'Authorization' in self.session.headers:
            del self.session.headers['Authorization']
