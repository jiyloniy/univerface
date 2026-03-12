# 🤖 DeepFace - Face Recognition

UniFace dasturida **DeepFace** kutubxonasi ishlatiladi - bu zamonaviy va aniq face recognition texnologiyasi.

## 🌟 DeepFace Afzalliklari

### ✅ Nima uchun DeepFace?

1. **Oson o'rnatish** - dlib, CMake kerak emas
2. **Ko'p modellar** - 8 ta turli xil model
3. **Yuqori aniqlik** - State-of-the-art natijalar
4. **Yaxshi dokumentatsiya** - Facebook Research tomonidan
5. **Faol rivojlanish** - Muntazam yangilanishlar

### ❌ face-recognition kutubxonasidan farqi

| Xususiyat | face-recognition | DeepFace |
|-----------|-----------------|----------|
| O'rnatish | Qiyin (dlib, CMake) | Oson |
| Modellar | 1 ta (dlib) | 8 ta |
| Aniqlik | Yaxshi | A'lo |
| Backend | dlib | TensorFlow, PyTorch |
| Tezlik | Tez | O'rtacha-Tez |
| Hujjat | Oddiy | Batafsil |

## 🎭 Mavjud Modellar

### 1. **VGG-Face** 
- Embedding size: 2622
- Aniqlik: Yuqori
- Tezlik: Sekin
- Ishlatish: Research

### 2. **Facenet** ⭐
- Embedding size: 128
- Aniqlik: Yaxshi
- Tezlik: Tez
- Ishlatish: Production (tavsiya etiladi)

### 3. **Facenet512** ⭐⭐
- Embedding size: 512
- Aniqlik: Juda yuqori
- Tezlik: O'rtacha
- Ishlatish: Production (eng yaxshi tanlov)

### 4. **OpenFace**
- Embedding size: 128
- Aniqlik: O'rtacha
- Tezlik: Juda tez
- Ishlatish: Real-time applications

### 5. **DeepFace**
- Embedding size: 4096
- Aniqlik: Yuqori
- Tezlik: Sekin
- Ishlatish: Research

### 6. **DeepID**
- Embedding size: 160
- Aniqlik: Yaxshi
- Tezlik: O'rtacha
- Ishlatish: General purpose

### 7. **ArcFace** ⭐⭐⭐
- Embedding size: 512
- Aniqlik: Eng yuqori
- Tezlik: O'rtacha
- Ishlatish: Yuqori aniqlik kerak bo'lganda

### 8. **Dlib**
- Embedding size: 128
- Aniqlik: Yaxshi
- Tezlik: Tez
- Ishlatish: Classic, face-recognition alternativasi

### 9. **SFace**
- Embedding size: 128
- Aniqlik: Yaxshi
- Tezlik: Juda tez
- Ishlatish: Edge devices

## 🔍 Detection Backends

### 1. **opencv** ⭐
- Tezlik: Eng tez
- Aniqlik: O'rtacha
- GPU: Yo'q
- Tavsiya: Real-time applications

### 2. **ssd**
- Tezlik: Tez
- Aniqlik: Yaxshi
- GPU: Ha
- Tavsiya: GPU mavjud bo'lsa

### 3. **dlib**
- Tezlik: Sekin
- Aniqlik: Yaxshi
- GPU: Yo'q
- Tavsiya: Classic method

### 4. **mtcnn**
- Tezlik: O'rtacha
- Aniqlik: Yaxshi
- GPU: Ha
- Tavsiya: Multiple faces

### 5. **retinaface** ⭐⭐
- Tezlik: O'rtacha
- Aniqlik: Eng yuqori
- GPU: Tavsiya etiladi
- Tavsiya: Production (eng yaxshi tanlov)

### 6. **mediapipe**
- Tezlik: Juda tez
- Aniqlik: Yaxshi
- GPU: Yo'q
- Tavsiya: Mobile, Edge

## 📐 Distance Metrics

### 1. **cosine** ⭐ (tavsiya etiladi)
- Formula: `1 - (A·B) / (||A|| ||B||)`
- Range: 0-2
- Threshold: 0.3-0.5
- Ishlatish: Odatdagi holat

### 2. **euclidean**
- Formula: `√(Σ(A-B)²)`
- Range: 0-∞
- Threshold: Model ga bog'liq
- Ishlatish: Ba'zi hollarda

### 3. **euclidean_l2**
- Formula: Normalized euclidean
- Range: 0-2
- Threshold: Model ga bog'liq
- Ishlatish: Normalized data uchun

## ⚙️ Sozlamalar (config.py)

### Tezlik va Aniqlik Balans

**Eng tez (real-time)**:
```python
FACE_DETECTION_BACKEND = "opencv"
FACE_RECOGNITION_MODEL = "OpenFace"
FACE_DISTANCE_METRIC = "cosine"
VERIFICATION_THRESHOLD = 0.5
MIN_DETECTION_CONFIDENCE = 0.4
```

**Muvozanatli (tavsiya etiladi)** ⭐:
```python
FACE_DETECTION_BACKEND = "opencv"
FACE_RECOGNITION_MODEL = "Facenet512"
FACE_DISTANCE_METRIC = "cosine"
VERIFICATION_THRESHOLD = 0.4
MIN_DETECTION_CONFIDENCE = 0.4
```

**Eng aniq (production)**:
```python
FACE_DETECTION_BACKEND = "retinaface"
FACE_RECOGNITION_MODEL = "ArcFace"
FACE_DISTANCE_METRIC = "cosine"
VERIFICATION_THRESHOLD = 0.3
MIN_DETECTION_CONFIDENCE = 0.5
```

**GPU mavjud bo'lsa**:
```python
FACE_DETECTION_BACKEND = "retinaface"
FACE_RECOGNITION_MODEL = "Facenet512"
FACE_DISTANCE_METRIC = "cosine"
VERIFICATION_THRESHOLD = 0.4
MIN_DETECTION_CONFIDENCE = 0.4
```

## 🎯 Threshold Sozlash

### VERIFICATION_THRESHOLD

Bu ikkita yuzni solishtirish uchun threshold:

- **0.2-0.3**: Juda qattiq - Faqat bir xil yuz
- **0.3-0.4**: Qattiq - Tavsiya etiladi 
- **0.4-0.5**: O'rtacha - Moslashuvchan
- **0.5-0.7**: Yumshoq - Ko'p false positive

### MIN_DETECTION_CONFIDENCE

Face detection ishonch darajasi:

- **0.6-0.9**: Faqat aniq yuzlar
- **0.4-0.6**: Tavsiya etiladi
- **0.2-0.4**: Ko'p yuzni qabul qiladi

## 📦 Birinchi Ishga Tushirish

### Model Yuklash

Birinchi marta ishga tushirilganda DeepFace modellarni yuklab oladi:

```
Downloading model: Facenet512
URL: https://github.com/serengil/deepface_models/releases/download/...
Size: ~100MB
Location: ~/.deepface/weights/
```

**Eslatma**: 
- Internet kerak
- 5-10 daqiqa vaqt olishi mumkin
- Modellar `~/.deepface/weights/` papkasida saqlanadi
- Keyingi safar tez ishlaydi

### Cache

DeepFace avtomatik cache qiladi:
- Modellar: `~/.deepface/weights/`
- Database: Face embeddings xotirada

## 🧪 Test Qilish

### Oddiy Test

```python
from deepface import DeepFace

# Yuzni aniqlash
face = DeepFace.extract_faces(
    img_path="image.jpg",
    detector_backend="opencv"
)
print(f"Topilgan yuzlar: {len(face)}")

# Embedding olish
result = DeepFace.represent(
    img_path="image.jpg",
    model_name="Facenet512"
)
print(f"Embedding size: {len(result[0]['embedding'])}")

# Ikkita yuzni solishtirish
result = DeepFace.verify(
    img1_path="person1.jpg",
    img2_path="person2.jpg",
    model_name="Facenet512"
)
print(f"Bir xil yuz: {result['verified']}")
print(f"Distance: {result['distance']}")
```

### Performance Test

```python
import time
from deepface import DeepFace

start = time.time()
result = DeepFace.represent(
    img_path="image.jpg",
    model_name="Facenet512",
    detector_backend="opencv"
)
end = time.time()

print(f"Vaqt: {end - start:.2f} sekund")
```

## 🔧 Troubleshooting

### TensorFlow xatoliklari

```bash
pip install tensorflow==2.15.0 tf-keras==2.15.0
```

### GPU konfiguratsiyasi

```python
import tensorflow as tf

# GPU mavjudligini tekshirish
print("GPU:", tf.config.list_physical_devices('GPU'))

# GPU xotirasini cheklash
gpus = tf.config.list_physical_devices('GPU')
if gpus:
    tf.config.set_logical_device_configuration(
        gpus[0],
        [tf.config.LogicalDeviceConfiguration(memory_limit=2048)]
    )
```

### Loglarni o'chirish

```python
import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'

import warnings
warnings.filterwarnings('ignore')
```

## 📚 Qo'shimcha Resurslar

- [DeepFace GitHub](https://github.com/serengil/deepface)
- [DeepFace Dokumentatsiya](https://github.com/serengil/deepface/blob/master/README.md)
- [Face Recognition Paper](https://arxiv.org/abs/1503.03832)
- [ArcFace Paper](https://arxiv.org/abs/1801.07698)

## 🎓 Best Practices

1. **Model tanlash**: Facenet512 yoki ArcFace
2. **Detector**: opencv (tez) yoki retinaface (aniq)
3. **Metric**: cosine (standart)
4. **Threshold**: 0.4 dan boshlang, sozlang
5. **Preprocessing**: DeepFace avtomatik qiladi
6. **Cache**: Embeddings ni database da saqlang
7. **Performance**: Har ikkinchi frame ni qayta ishlash

---

© 2026 UniFace Team
