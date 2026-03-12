# 📦 UniFace - Loyiha To'liq Ma'lumoti

## 🎯 Loyiha Haqida

**UniFace** - bu zamonaviy face recognition texnologiyasidan foydalangan holda davomatni avtomatik boshqarish tizimi. PyQt6 da yaratilgan chiroylik va professional desktop dastur.

## 📁 Yaratilgan Fayllar

### Asosiy Dastur Fayllari

1. **`main.py`** - Asosiy entry point, dasturni ishga tushurish
2. **`config.py`** - Barcha sozlamalar va konfiguratsiyalar
3. **`api_client.py`** - Backend API bilan ishlash uchun client
4. **`utils.py`** - Face recognition va yordamchi funksiyalar
5. **`login_window.py`** - Zamonaviy login oynasi (PyQt6)
6. **`face_recognition_window.py`** - Asosiy face detection oynasi

### Sozlash Fayllari

7. **`requirements.txt`** - Python dependencies
8. **`.env.example`** - Environment sozlamalari namunasi
9. **`.gitignore`** - Git ignore fayli

### O'rnatish va Ishga Tushirish Skriptlari

10. **`install.bat`** - Windows uchun o'rnatish skripti
11. **`install.sh`** - Linux/Mac uchun o'rnatish skripti
12. **`run.bat`** - Windows uchun ishga tushirish skripti
13. **`run.sh`** - Linux/Mac uchun ishga tushirish skripti

### Dokumentatsiya

14. **`README.md`** - To'liq loyiha dokumentatsiyasi
15. **`QUICK_START.md`** - Tezkor boshlash qo'llanmasi
16. **`API_REQUIREMENTS.md`** - Backend API talablari
17. **`PROJECT_SUMMARY.md`** - Ushbu fayl

## 🎨 Xususiyatlar

### ✨ UI/UX Xususiyatlari

- **Zamonaviy Dizayn**: Gradient backgrounds, shadows, smooth animations
- **Responsive Layout**: Moslashuvchan interfeys
- **Real-time Updates**: Jonli yangilanishlar
- **Professional Colors**: Rang sxemasi va iconlar
- **User Feedback**: Xatoliklar va muvaffaqiyatlar uchun visual feedback

### 🔧 Funksional Xususiyatlar

- **Xavfsiz Login**: Username/password autentifikatsiya
- **Face Detection**: Real-time yuz aniqlash (DeepFace)
- **Multiple Models**: VGG-Face, Facenet, ArcFace va boshqalar
- **Face Recognition**: Yuqori aniqlikda foydalanuvchilarni tanish
- **Multi-face Detection**: Bir vaqtda ko'p yuzni aniqlash
- **Auto Attendance**: Avtomatik davomat yuborish
- **Local Storage**: Ma'lumotlar va rasmlarni local saqlash
- **Cloud Sync**: Backend bilan sinxronizatsiya
- **Late Detection**: Kech qolishni avtomatik aniqlash
- **Statistics**: Real-time statistika va hisobotlar

### ⚡ Performance Optimizations

- **Frame Skipping**: Har ikkinchi kadrni qayta ishlash
- **Image Scaling**: Kichikroq o'lchamda face detection
- **Threading**: Face detection alohida threadda
- **Caching**: Face encodings ni xotirada saqlash
- **Efficient API Calls**: Faqat zarur ma'lumotlarni yuborish

## 📊 Texnik Tafsilotlar

### Texnologiyalar

- **GUI Framework**: PyQt6 6.6.1
- **Face Recognition**: DeepFace 0.0.91 + TensorFlow 2.15.0
- **Computer Vision**: OpenCV 4.9.0
- **HTTP Client**: requests 2.31.0
- **Image Processing**: Pillow 10.2.0, numpy 1.26.3

### Arxitektura

```
┌─────────────────┐
│   Login Window  │
└────────┬────────┘
         │ login_successful signal
         ▼
┌─────────────────────────────────┐
│  Face Recognition Window        │
│  ┌───────────────────────────┐  │
│  │  FaceDetectionThread      │  │
│  │  (Camera + Detection)     │  │
│  └────────────┬──────────────┘  │
│               │ frame_ready      │
│               ▼                  │
│  ┌───────────────────────────┐  │
│  │  FaceRecognitionManager   │  │
│  │  (Face matching)          │  │
│  └───────────────────────────┘  │
└────────────┬────────────────────┘
             │
             ▼
     ┌──────────────┐
     │  API Client  │
     └──────┬───────┘
            │
            ▼
     ┌──────────────┐
     │   Backend    │
     │   (Django)   │
     └──────────────┘
```

### Ma'lumotlar Oqimi

1. **Login**: Username/parol → Backend → Token olish
2. **Face Data Load**: Backend → JSON → FaceRecognitionManager
3. **Detection**: Camera → Face locations → Face encodings
4. **Recognition**: Face encodings → Compare → User match
5. **Attendance**: User data → Image save → Backend POST

## 🚀 Ishga Tushirish

### Tezkor Boshlash

```bash
# 1. O'rnatish
install.bat  # Windows
./install.sh # Linux/Mac

# 2. .env yaratish
copy .env.example .env

# 3. .env sozlash
# API_BASE_URL=http://your-backend-url/api

# 4. Ishga tushirish
run.bat      # Windows
./run.sh     # Linux/Mac
```

### Manual Ishga Tushirish

```bash
# Virtual environment yaratish
python -m venv venv

# Faollashtirish
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# Dependencies o'rnatish
pip install -r requirements.txt

# Dasturni ishga tushirish
python main.py
```

## 📝 Backend Requirements

Backend quyidagi endpointlarga ega bo'lishi kerak:

- `POST /api/auth/login/` - Login
- `GET /api/face-data/` - Face encodings olish
- `POST /api/attendance/` - Davomat yuborish
- `PATCH /api/attendance/<id>/` - Davomat yangilash
- `GET /api/users/<id>/` - User ma'lumotlari

Batafsil: [API_REQUIREMENTS.md](API_REQUIREMENTS.md)

## 🎯 Foydalanish Stsenariylari

### 1. Talabalar Davomati

```
1. Dars boshlanadi
2. Admin login qiladi
3. Face recognition boshlanadi
4. Talabalar kameraga qarashadi
5. Avtomatik davomat yuboriladi
   - 08:30 dan oldin: "present"
   - 09:00 dan keyin: "late"
```

### 2. Xodimlar Ish Vaqti

```
1. Xodim ishga keladi
2. Kameraga qarash (check-in)
3. Ishlaydi...
4. Ishdan ketadi
5. Kameraga qarash (check-out)
6. Ishlangan vaqt hisoblanadi
```

### 3. Ko'p Kishilik Tadbirlar

```
1. Bir necha kishi bir vaqtda kirib keladi
2. Barcha yuzlar bir vaqtda aniqlanadi
3. Har biri alohida qayd qilinadi
4. Duplicate lar oldini olish (bugun allaqachon qayd qilingan)
```

## 🔧 Sozlamalar

### Face Recognition Sozlamalari

```python
# config.py

# Detection modeli
FACE_DETECTION_MODEL = "hog"  # "hog" yoki "cnn"
# hog - tez, cnn - aniq

# Recognition tolerance
FACE_RECOGNITION_TOLERANCE = 0.6  # 0.1-1.0
# Past qiymat = qattiqroq, Yuqori qiymat = yumshoqroq

# Minimal confidence
MIN_DETECTION_CONFIDENCE = 0.5  # 0.0-1.0
# Faqat ishonchliligi yuqori bo'lgan natijalar
```

### Camera Sozlamalari

```python
# Camera index
CAMERA_INDEX = 0  # 0, 1, 2, ...

# Resolution
CAMERA_WIDTH = 1280
CAMERA_HEIGHT = 720

# FPS
CAMERA_FPS = 30
```

### Vaqt Sozlamalari

```python
# Kech qolish vaqti
LATE_TIME_THRESHOLD = "09:00:00"

# Ish vaqti
WORK_START_TIME = "08:30:00"
WORK_END_TIME = "17:30:00"
```

## 🐛 Troubleshooting

### DeepFace modellari yuklanmayapti

**Muammo**: Internet kerak, modellar yuklanmayapti

**Yechim**:
1. Internet bilan ulanganligini tekshiring
2. Birinchi marta 5-10 daqiqa kutish kerak
3. Modellar `~/.deepface` papkasiga yuklanadi

### TensorFlow xatoliklari

**Muammo**: TensorFlow import xatoliklari

**Yechim**:
```bash
pip install tensorflow==2.15.0 tf-keras==2.15.0
```

### Kamera ochilmayapti

**Muammo**: Kamera topilmadi yoki band

**Yechim**:
```python
# config.py da
CAMERA_INDEX = 1  # Boshqa raqam sinab ko'ring
```

### Backend ga ulanmayapti

**Muammo**: Connection refused

**Yechim**:
1. Backend ishlyotganligini tekshiring
2. `.env` da URL to'g'ri ekanligini tekshiring
3. CORS sozlamalarni tekshiring

### Face aniqlashda muammo

**Muammo**: Yuzlar aniqlanmayapti yoki noto'g'ri tanilmoqda

**Yechim**:
```python
# config.py
FACE_RECOGNITION_TOLERANCE = 0.7  # Ko'proq moslashuvchan
MIN_DETECTION_CONFIDENCE = 0.4   # Pastroq threshold
```

## 📈 Performance Tips

### Tezroq ishlash uchun:

```python
FACE_DETECTION_MODEL = "hog"  # CNN dan 2-3 barobar tez
CAMERA_WIDTH = 640            # Kichikroq resolution
CAMERA_HEIGHT = 480
process_this_frame = True     # Har ikkinchi kadrni o'tkazib yuborish
```

### Aniqroq tanish uchun:

```python
FACE_DETECTION_MODEL = "cnn"        # GPU kerak
FACE_RECOGNITION_TOLERANCE = 0.5    # Qattiqroq
MIN_DETECTION_CONFIDENCE = 0.7      # Yuqoriroq threshold
CAMERA_WIDTH = 1280                 # Yuqori resolution
```

## 📦 Deployment

### Windows Executable Yaratish

```bash
pip install pyinstaller

pyinstaller --onefile --windowed --name UniFace --icon=icon.ico main.py
```

### Linux Package

```bash
# AppImage yaratish
pip install pyinstaller

pyinstaller --onefile --name UniFace main.py
```

## 🔐 Xavfsizlik

- Tokenlar xavfsiz saqlanadi (faqat xotirada)
- Parollar hash qilingan holda yuboriladi
- HTTPS ishlatish tavsiya etiladi
- Local fayllar himoyalangan papkada
- .env faylini git ga qo'shmaslik

## 📚 Kelajakdagi Rivojlantirish

### Qo'shilishi mumkin bo'lgan xususiyatlar:

- [ ] Multi-camera support
- [ ] Offline mode (local database)
- [ ] Face registration through app
- [ ] Statistics dashboard
- [ ] Export reports (PDF, Excel)
- [ ] Email notifications
- [ ] Telegram bot integration
- [ ] Mobile app (React Native)
- [ ] Web version (React)
- [ ] Admin panel (Django Admin)

## 👥 Jamoa

**Yaratuvchi**: UniFace Team  
**Versiya**: 1.0.0  
**Sana**: 12-Mart, 2026  
**Litsenziya**: Proprietary

## 📞 Qo'llab-quvvatlash

Savollar yoki muammolar bo'lsa:

1. README.md ni o'qing
2. QUICK_START.md ga qarang
3. API_REQUIREMENTS.md ni tekshiring
4. Debug mode ni yoqing (`DEBUG=True`)
5. Loglarni ko'ring

---

**🎉 UniFace bilan ishlashdan zavq oling!**

© 2026 UniFace. Barcha huquqlar himoyalangan.
