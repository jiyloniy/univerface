"""
Yordamchi funksiyalar - Face recognition (DeepFace)
"""
from deepface import DeepFace
import cv2
import numpy as np
from pathlib import Path
from typing import List, Tuple, Optional, Dict
import json
import config
from datetime import datetime
import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'  # TensorFlow loglarini o'chirish
import warnings
warnings.filterwarnings('ignore')


class FaceRecognitionManager:
    """Face recognition boshqaruvi (DeepFace)"""
    
    def __init__(self):
        self.known_face_embeddings = []
        self.known_face_data = []  # {user_id, name, role, etc.}
        self.face_database_path = config.FACE_DATA_DIR
        self.process_this_frame = True
        
        # DeepFace modelini oldindan yuklash
        print(f"DeepFace modeli yuklanmoqda: {config.FACE_RECOGNITION_MODEL}...")
        try:
            DeepFace.build_model(config.FACE_RECOGNITION_MODEL)
            print("Model muvaffaqiyatli yuklandi!")
        except Exception as e:
            print(f"Model yuklashda xatolik: {e}")
        
    def load_face_data_from_api(self, face_data_list: List[Dict]) -> int:
        """
        API dan kelgan face ma'lumotlarini yuklash
        face_data_list: [{'user': {...}, 'face_image': {...}, 'encoding': '...'}]
        """
        loaded_count = 0
        
        for data in face_data_list:
            try:
                user = data.get('user', {})
                face_image = data.get('face_image', {})
                embedding_str = data.get('encoding')
                
                if embedding_str:
                    # Encoding ni numpy array ga aylantirish
                    embedding = self.decode_face_embedding(embedding_str)
                    
                    if embedding is not None:
                        self.known_face_embeddings.append(embedding)
                        self.known_face_data.append({
                            'user_id': user.get('id'),
                            'username': user.get('username'),
                            'full_name': f"{user.get('first_name', '')} {user.get('last_name', '')}".strip(),
                            'role': user.get('role'),
                            'face_image_id': face_image.get('id'),
                            'profile_image': user.get('img'),
                        })
                        loaded_count += 1
            except Exception as e:
                print(f"Face ma'lumotni yuklashda xatolik: {e}")
                continue
        
        print(f"{loaded_count} ta face embedding yuklandi")
        return loaded_count
    
    def load_face_data_from_files(self, face_dir: Path) -> int:
        """
        Local fayllardan face embedding'larni yuklash
        """
        loaded_count = 0
        
        # Har bir user uchun papka
        for user_folder in face_dir.iterdir():
            if not user_folder.is_dir():
                continue
            
            # User ID ni olish
            try:
                user_id = int(user_folder.name)
            except ValueError:
                continue
            
            # User ma'lumotlar faylini o'qish
            user_info_file = user_folder / "user_info.json"
            if not user_info_file.exists():
                continue
            
            with open(user_info_file, 'r', encoding='utf-8') as f:
                user_info = json.load(f)
            
            # Embedding faylini o'qish
            embedding_file = user_folder / "embedding.json"
            if embedding_file.exists():
                try:
                    with open(embedding_file, 'r', encoding='utf-8') as f:
                        embedding_data = json.load(f)
                        embedding = np.array(embedding_data)
                        
                        self.known_face_embeddings.append(embedding)
                        self.known_face_data.append(user_info)
                        loaded_count += 1
                except Exception as e:
                    print(f"Embedding yuklashda xatolik {embedding_file}: {e}")
        
        return loaded_count
    
    def save_face_data_to_file(self, user_info: Dict, face_image: np.ndarray, 
                                 user_folder: Path):
        """
        Foydalanuvchi ma'lumotlari va yuz rasmini saqlash
        """
        user_folder.mkdir(parents=True, exist_ok=True)
        
        # User info ni saqlash
        user_info_file = user_folder / "user_info.json"
        with open(user_info_file, 'w', encoding='utf-8') as f:
            json.dump(user_info, f, ensure_ascii=False, indent=2)
        
        # Face rasmni saqlash
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        image_file = user_folder / f"face_{timestamp}.jpg"
        cv2.imwrite(str(image_file), face_image)
        
        # Embedding ni hisoblash va saqlash
        try:
            embedding = DeepFace.represent(
                img_path=face_image,
                model_name=config.FACE_RECOGNITION_MODEL,
                enforce_detection=False
            )[0]["embedding"]
            
            embedding_file = user_folder / "embedding.json"
            with open(embedding_file, 'w') as f:
                json.dump(embedding, f)
        except Exception as e:
            print(f"Embedding hisoblashda xatolik: {e}")
        
        return image_file
    
    def encode_face_embedding(self, embedding: np.ndarray) -> str:
        """
        numpy array ni string ga aylantirish (database ga saqlash uchun)
        """
        return json.dumps(embedding.tolist() if isinstance(embedding, np.ndarray) else embedding)
    
    def decode_face_embedding(self, embedding_str: str) -> Optional[np.ndarray]:
        """
        string ni numpy array ga aylantirish
        """
        try:
            embedding_list = json.loads(embedding_str)
            return np.array(embedding_list)
        except Exception as e:
            print(f"Embedding decode xatolik: {e}")
            return None
    
    def detect_faces(self, frame: np.ndarray, scale: float = 0.25) -> List[Tuple]:
        """
        Kadrda yuzlarni aniqlash (DeepFace)
        Returns: [{'location': (top, right, bottom, left), 'name': str, 'confidence': float, 'user_data': dict}, ...]
        """
        results = []
        
        # Performans uchun har ikkinchi kadrni qayta ishlash
        if not self.process_this_frame:
            self.process_this_frame = True
            return results
        
        try:
            # DeepFace bilan yuzlarni aniqlash
            face_objs = DeepFace.extract_faces(
                img_path=frame,
                detector_backend=config.FACE_DETECTION_BACKEND,
                enforce_detection=False,
                align=True
            )
            
            for face_obj in face_objs:
                # Yuz koordinatalari
                facial_area = face_obj.get('facial_area', {})
                x = facial_area.get('x', 0)
                y = facial_area.get('y', 0)
                w = facial_area.get('w', 0)
                h = facial_area.get('h', 0)
                
                confidence_detection = face_obj.get('confidence', 0)
                
                if confidence_detection < config.MIN_DETECTION_CONFIDENCE:
                    continue
                
                # Face location (top, right, bottom, left) formatda
                top = y
                right = x + w
                bottom = y + h
                left = x
                
                # Face embedding olish
                try:
                    face_image = face_obj.get('face', frame[y:y+h, x:x+w])
                    
                    embedding_obj = DeepFace.represent(
                        img_path=face_image,
                        model_name=config.FACE_RECOGNITION_MODEL,
                        enforce_detection=False
                    )
                    
                    if not embedding_obj:
                        continue
                    
                    embedding = np.array(embedding_obj[0]["embedding"])
                    
                    # Ma'lum yuzlar bilan solishtirish
                    name = "Noma'lum"
                    confidence = 0.0
                    user_data = None
                    
                    if len(self.known_face_embeddings) > 0:
                        min_distance = float('inf')
                        best_match_index = -1
                        
                        for idx, known_embedding in enumerate(self.known_face_embeddings):
                            # Cosine distance yoki Euclidean
                            if config.FACE_DISTANCE_METRIC == "cosine":
                                distance = self._cosine_distance(embedding, known_embedding)
                            else:
                                distance = np.linalg.norm(embedding - known_embedding)
                            
                            if distance < min_distance:
                                min_distance = distance
                                best_match_index = idx
                        
                        # Threshold bilan solishtirish
                        if min_distance < config.VERIFICATION_THRESHOLD and best_match_index >= 0:
                            confidence = 1.0 - min_distance
                            user_data = self.known_face_data[best_match_index]
                            name = user_data.get('full_name') or user_data.get('username')
                    
                    results.append({
                        'location': (top, right, bottom, left),
                        'name': name,
                        'confidence': confidence,
                        'user_data': user_data
                    })
                
                except Exception as e:
                    print(f"Face embedding olishda xatolik: {e}")
                    continue
        
        except Exception as e:
            print(f"Face detection xatolik: {e}")
        
        self.process_this_frame = False
        return results
    
    def _cosine_distance(self, embedding1: np.ndarray, embedding2: np.ndarray) -> float:
        """Cosine distance hisoblash"""
        try:
            dot_product = np.dot(embedding1, embedding2)
            norm1 = np.linalg.norm(embedding1)
            norm2 = np.linalg.norm(embedding2)
            
            if norm1 == 0 or norm2 == 0:
                return 1.0
            
            cosine_similarity = dot_product / (norm1 * norm2)
            return 1.0 - cosine_similarity
        except:
            return 1.0
    
    def get_face_embedding_from_image(self, image: np.ndarray) -> Optional[np.ndarray]:
        """
        Rasmdan face embedding olish
        """
        try:
            embedding_obj = DeepFace.represent(
                img_path=image,
                model_name=config.FACE_RECOGNITION_MODEL,
                detector_backend=config.FACE_DETECTION_BACKEND,
                enforce_detection=False
            )
            
            if embedding_obj:
                return np.array(embedding_obj[0]["embedding"])
            return None
        except Exception as e:
            print(f"Face embedding olishda xatolik: {e}")
            return None


def draw_face_box(frame: np.ndarray, location: Tuple[int, int, int, int], 
                   name: str, confidence: float, color: Tuple[int, int, int] = (0, 255, 0)):
    """
    Yuz atrofida to'rtburchak va nom chizish
    """
    top, right, bottom, left = location
    
    # To'rtburchak chizish
    cv2.rectangle(frame, (left, top), (right, bottom), color, 2)
    
    # Nom va confidence uchun fon
    cv2.rectangle(frame, (left, bottom - 35), (right, bottom), color, cv2.FILLED)
    
    # Nom va confidence
    font = cv2.FONT_HERSHEY_DUPLEX
    text = f"{name} ({confidence:.0%})"
    cv2.putText(frame, text, (left + 6, bottom - 6), font, 0.6, (255, 255, 255), 1)
    
    return frame


def save_attendance_image(frame: np.ndarray, user_id: int, event_type: str = "check_in") -> Path:
    """
    Davomat rasmini saqlash
    """
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    date_folder = config.ATTENDANCE_IMAGES_DIR / datetime.now().strftime("%Y/%m/%d")
    date_folder.mkdir(parents=True, exist_ok=True)
    
    filename = f"user_{user_id}_{event_type}_{timestamp}.jpg"
    filepath = date_folder / filename
    
    cv2.imwrite(str(filepath), frame, [cv2.IMWRITE_JPEG_QUALITY, config.IMAGE_QUALITY])
    
    return filepath


def get_status_color(confidence: float) -> Tuple[int, int, int]:
    """
    Confidence asosida rang qaytarish (BGR format)
    """
    if confidence >= 0.8:
        return (0, 255, 0)  # Yashil
    elif confidence >= 0.6:
        return (0, 255, 255)  # Sariq
    else:
        return (0, 0, 255)  # Qizil
