# Backend API Requirements

UniFace client uchun kerakli backend API endpointlari

## 🔐 Authentication

### POST `/api/auth/login/`

Login qilish va token olish

**Request:**
```json
{
  "username": "admin",
  "password": "password123"
}
```

**Response (200 OK):**
```json
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": {
    "id": 1,
    "username": "admin",
    "first_name": "Admin",
    "last_name": "User",
    "email": "admin@example.com",
    "role": "admin"
  }
}
```

**Response (400/401):**
```json
{
  "detail": "Login yoki parol noto'g'ri"
}
```

---

## 👤 Face Data

### GET `/api/face-data/`

Barcha foydalanuvchilarning face encoding ma'lumotlari

**Headers:**
```
Authorization: Bearer <token>
```

**Response (200 OK):**
```json
[
  {
    "user": {
      "id": 1,
      "username": "john_doe",
      "first_name": "John",
      "last_name": "Doe",
      "email": "john@example.com",
      "role": "student",
      "phone": "+998901234567",
      "img": "/media/profile_images/user1.jpg"
    },
    "face_image": {
      "id": 1,
      "image": "/media/face_images/2026/03/face1.jpg",
      "is_verified": true,
      "created_at": "2026-03-01T10:00:00Z"
    },
    "encoding": "[0.123, -0.456, 0.789, ...]"  // 128 elementli array (JSON string)
  },
  {
    "user": {...},
    "face_image": {...},
    "encoding": "[...]"
  }
]
```

**Izoh:** `encoding` - bu DeepFace library dan olingan face embedding (vector) ning JSON string ko'rinishi. Model ga qarab o'lcham o'zgaradi:
- Facenet: 128 dimensional
- Facenet512: 512 dimensional
- VGG-Face: 2622 dimensional
- ArcFace: 512 dimensional

---

## 📊 Attendance

### POST `/api/attendance/`

Davomat ma'lumotlarini qo'shish yoki yangilash

**Headers:**
```
Authorization: Bearer <token>
Content-Type: multipart/form-data
```

**Request (multipart/form-data):**
```
user: 5                              # User ID (integer)
admin: 1                             # Admin/Staff ID (integer, optional)
status: "present"                    # "present", "late", "absent", "left"
check_in_time: "2026-03-12T08:45:00" # ISO format timestamp
check_out_time: "2026-03-12T17:30:00"# ISO format timestamp (optional)
detection_confidence: 0.95           # Float (0.0 - 1.0)
notes: "Avtomatik aniqlandi"         # String (optional)
check_in_image: <file>               # Image file (optional)
check_out_image: <file>              # Image file (optional)
```

**Response (201 Created):**
```json
{
  "id": 123,
  "user": {
    "id": 5,
    "username": "student1",
    "full_name": "Ali Valiyev"
  },
  "date": "2026-03-12",
  "check_in_time": "2026-03-12T08:45:00Z",
  "check_out_time": null,
  "status": "present",
  "detection_confidence": 0.95,
  "notes": "Avtomatik aniqlandi",
  "check_in_image": "/media/attendance_images/2026/03/12/user5_check_in_20260312_084500.jpg",
  "check_out_image": null,
  "created_at": "2026-03-12T08:45:00Z"
}
```

**Response (400):**
```json
{
  "detail": "Bu foydalanuvchi bugun allaqachon check-in qilgan",
  "user": 5,
  "date": "2026-03-12"
}
```

---

### PATCH `/api/attendance/<id>/`

Mavjud davomatni yangilash (check-out uchun)

**Headers:**
```
Authorization: Bearer <token>
Content-Type: multipart/form-data
```

**Request:**
```
check_out_time: "2026-03-12T17:30:00"
check_out_image: <file>
status: "left"
```

**Response (200 OK):**
```json
{
  "id": 123,
  "check_out_time": "2026-03-12T17:30:00Z",
  "status": "left",
  "duration": "8:45",
  "check_out_image": "/media/attendance_images/..."
}
```

---

## 👥 Users

### GET `/api/users/<id>/`

Foydalanuvchi ma'lumotlarini olish

**Headers:**
```
Authorization: Bearer <token>
```

**Response (200 OK):**
```json
{
  "id": 5,
  "username": "student1",
  "first_name": "Ali",
  "last_name": "Valiyev",
  "email": "ali@example.com",
  "role": "student",
  "phone": "+998901234567",
  "birth_date": "2005-05-15",
  "img": "/media/profile_images/student1.jpg",
  "faculty": {
    "id": 1,
    "name": "IT fakulteti",
    "code": "IT"
  },
  "group": {
    "id": 1,
    "name": "IT-21",
    "code": "IT21"
  },
  "student_status": "active",
  "enrollment_date": "2021-09-01"
}
```

---

## 📸 Face Images

### PATCH `/api/face-images/<id>/`

Face encoding ma'lumotlarini yangilash

**Headers:**
```
Authorization: Bearer <token>
Content-Type: application/json
```

**Request:**
```json
{
  "encoding": "[0.123, -0.456, 0.789, ...]",
  "is_verified": true
}
```

**Response (200 OK):**
```json
{
  "id": 1,
  "user": 5,
  "encoding": "[0.123, -0.456, 0.789, ...]",
  "is_verified": true,
  "updated_at": "2026-03-12T10:00:00Z"
}
```

---

## 🔒 Permissions

### Required Permissions

- **Login:** Hammaga ochiq
- **Face Data:** Authenticated users (admin, dean, teacher, staff)
- **Attendance:** Authenticated users
- **Users:** Authenticated users (o'z ma'lumotini ko'rish) yoki admin
- **Face Images:** Admin yoki face image owner

### CORS Settings

Client local da ishlaydi, shuning uchun CORS sozlamalari:

```python
# Django settings.py
CORS_ALLOWED_ORIGINS = [
    "http://localhost:8000",
    "http://127.0.0.1:8000",
]

# Yoki barcha originlarga ruxsat
CORS_ALLOW_ALL_ORIGINS = True  # Faqat development uchun
```

---

## 📝 Notes

### Face Encoding Format

Face encoding (embedding) - bu DeepFace modelidan olingan vector:

```python
from deepface import DeepFace
import numpy as np
import json

# Embedding ni hisoblash
result = DeepFace.represent(
    img_path="image.jpg",
    model_name="Facenet512",
    enforce_detection=False
)
embedding = result[0]["embedding"]

# Encoding ni saqlash (database uchun)
embedding_str = json.dumps(embedding)

# Encoding ni qaytarish
embedding_list = json.loads(embedding_str)
embedding = np.array(embedding_list)
```

### Image Upload

Rasmlar `multipart/form-data` formatda yuboriladi:

```python
# Python example
files = {
    'check_in_image': open('image.jpg', 'rb')
}
data = {
    'user': 5,
    'status': 'present'
}
response = requests.post(url, files=files, data=data, headers=headers)
```

### Date/Time Format

Barcha sana va vaqtlar **ISO 8601** formatda:
- `2026-03-12T08:45:00Z` (UTC)
- `2026-03-12` (faqat sana)

---

## 🧪 Test Endpoints

Backend ishlab chiqish jarayonida test qilish uchun:

```bash
# Login test
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin123"}'

# Face data test
curl -X GET http://localhost:8000/api/face-data/ \
  -H "Authorization: Bearer <token>"

# Attendance test
curl -X POST http://localhost:8000/api/attendance/ \
  -H "Authorization: Bearer <token>" \
  -F "user=5" \
  -F "status=present" \
  -F "detection_confidence=0.95"
```

---

## 📋 Django Views Example

```python
# views.py
from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def face_data_list(request):
    """Face ma'lumotlarini qaytarish"""
    face_images = FaceImage.objects.filter(is_verified=True)
    data = []
    
    for face_img in face_images:
        data.append({
            'user': UserSerializer(face_img.user).data,
            'face_image': FaceImageSerializer(face_img).data,
            'encoding': face_img.encoding
        })
    
    return Response(data)
```
