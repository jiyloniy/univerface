# UniFace - Tezkor Boshlash

## 🚀 5 Daqiqada Ishga Tushirish

### 1️⃣ O'rnatish (birinchi marta)

**Windows:**
```bash
install.bat
```

**Linux/Mac:**
```bash
chmod +x install.sh run.sh
./install.sh
```

### 2️⃣ Sozlash

`.env` faylini yarating va to'ldiring:
```env
API_BASE_URL=http://localhost:8000/api
CAMERA_INDEX=0
DEBUG=True
```

### 3️⃣ Ishga tushirish

**Windows:**
```bash
run.bat
```

**Linux/Mac:**
```bash
./run.sh
```

### 4️⃣ Login

- Username: admin (yoki sizning admin username)
- Password: sizning parolingiz

### 5️⃣ Face Recognition

1. "▶ Boshlash" tugmasini bosing
2. Kameraga yuzingizni ko'rsating
3. Avtomatik davomat yuboriladi!

## ❓ Tez-tez So'raladigan Savollar

### DeepFace modellari yuklanmayapti?

**Muammo**: Internet kerak, modellar yuklanmayapti

**Yechim**:
1. Internet bilan ulanganligini tekshiring
2. Birinchi marta ishga tushirilganda 5-10 daqiqa kutish kerak
3. Modellar `~/.deepface` papkasiga yuklanadi

### Qaysi modelni tanlash kerak?

**Tez ishlash uchun**:
```python
FACE_RECOGNITION_MODEL = "Facenet"  # Tez va aniq
FACE_DETECTION_BACKEND = "opencv"  # Eng tez
```

**Yuqori aniqlik uchun**:
```python
FACE_RECOGNITION_MODEL = "Facenet512"  # Eng aniq
FACE_DETECTION_BACKEND = "retinaface"  # Aniq detection
```

### Kamera ishlamayapti?

```python
# config.py da
CAMERA_INDEX = 1  # Boshqa kamera sinab ko'ring
```

### Backend ga ulanmayapti?

1. Backend ishlatyotganligini tekshiring
2. `.env` dagi URL to'g'riligini tekshiring
3. CORS sozlamalarni tekshiring

### Face aniqlashda muammo?

**Muammo**: Yuzlar aniqlanmayapti yoki noto'g'ri tanilmoqda

**Yechim**:
```python
# config.py
VERIFICATION_THRESHOLD = 0.5  # Ko'proq moslashuvchan
MIN_DETECTION_CONFIDENCE = 0.3  # Pastroq threshold
FACE_DETECTION_BACKEND = "retinaface"  # Yaxshiroq detector
```

## 📊 Performance Tips

### Tezroq ishlash uchun:

```python
# config.py
FACE_RECOGNITION_MODEL = "Facenet"  # Facenet512 dan tezroq
FACE_DETECTION_BACKEND = "opencv"  # Eng tez backend
CAMERA_WIDTH = 640  # Kichikroq resolution
CAMERA_HEIGHT = 480
```

### Aniqroq tanish uchun:

```python
# config.py
FACE_RECOGNITION_MODEL = "Facenet512"  # Eng aniq model
FACE_DETECTION_BACKEND = "retinaface"  # Aniq detection
VERIFICATION_THRESHOLD = 0.3  # Qattiqroq taqqoslash
CAMERA_WIDTH = 1280  # Yuqori resolution
```
# config.py
FACE_DETECTION_MODEL = "cnn"  # Aniqroq lekin sekinroq
FACE_RECOGNITION_TOLERANCE = 0.5  # Qattiqroq taqqoslash
```

## 🎯 Foydalanish Stsenariylari

### 1. Talabalar uchun davomat

- Dars boshida kameraga qarash
- Avtomatik "present" yoki "late" belgilanadi

### 2. Xodimlar uchun davomat

- Ishga kelganda check-in
- Ishdan ketganda check-out
- Ishlagan vaqt avtomatik hisoblanadi

### 3. Ko'p kishilik jarayonlar

- Bir vaqtda bir nechta yuz aniqlanadi
- Har biri alohida qayd qilinadi

## 📞 Yordam Kerakmi?

**Xatoliklar logini ko'rish:**
```bash
python main.py > app.log 2>&1
```

**Debug mode:**
```python
# config.py
DEBUG = True
```

---
💡 **Maslahat:** Yaxshi yoritilgan joyda ishlating va kameraga to'g'ridan-to'g'ri qarang!
