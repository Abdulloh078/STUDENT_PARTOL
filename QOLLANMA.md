# 📘 QO'LLANMA — REST API va DRF bilan tanishuv

**Mavzu:** REST API tamoyillari va Django REST Framework (DRF) kirish
**Akademik soat:** 2 soat
**Loyiha holati:** Student Portal — Custom User (email login, avatar, bio,
Profile), register/login/logout, `Course` modeli, permissions — hammasi
**tayyor**. Bugun `Course` uchun **birinchi API** ni yasaymiz.

---

## 🎯 Dars maqsadi

Bu darsdan keyin siz bilasiz:
- **REST** va **HTTP metodlari** (GET, POST, PUT, PATCH, DELETE) nima ekanini;
- **status kodlari** (200, 201, 400, 401, 403, 404, 500) nimani anglatishini;
- **JSON** format va API nima uchun kerakligini;
- **DRF** ni o'rnatib, `INSTALLED_APPS` ga qo'shishni;
- **Serializer** yozib, birinchi **API endpoint** yasashni;
- **Browsable API** (brauzerda ochiladigan API sahifasi) bilan ishlashni.

---

## 🧠 Kerakli tushunchalar (qisqacha)

- **API** — ikki dastur o'rtasidagi "ofitsiant". Mobil ilova API'dan ma'lumot
  so'raydi, API bazadan olib JSON ko'rinishida qaytaradi.
- **REST** — API yasash qoidalari. Har amal uchun HTTP metod:
  GET (olish), POST (qo'shish), PUT/PATCH (o'zgartirish), DELETE (o'chirish).
- **Status kod** — serverning javob belgisi: 200 OK, 201 yaratildi,
  400 noto'g'ri so'rov, 401 login kerak, 403 ruxsat yo'q, 404 topilmadi,
  500 server xatosi.
- **JSON** — dasturlar almashadigan matn formati (`{"title": "..."}`).
- **DRF** — Django uchun API yasash to'plami.
- **Serializer** — model (Python obyekti) bilan JSON o'rtasidagi "tarjimon".

---

## 📋 QADAMLAR (ketma-ket bajaring)

### ✅ QADAM 0 — Tayyorgarlik
```bash
pip install -r requirements.txt      # DRF ham o'rnatiladi
```

---

### ✅ QADAM 1 — DRF'ni ro'yxatga qo'shish (`config/settings.py`)

`INSTALLED_APPS` ro'yxatiga `'rest_framework'` ni qo'shing:
```python
INSTALLED_APPS = [
    # ... mavjud app'lar ...
    'rest_framework',   # <-- DRF (yangi)

    'accounts',
    'courses',
]
```

Faylning **oxiriga** DRF sozlamasini qo'shing (ixtiyoriy, lekin foydali):
```python
# ===== DRF sozlamalari =====
REST_FRAMEWORK = {
    # Browsable API ochiq bo'lishi uchun (o'qish hammaga, yozish login'ga):
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticatedOrReadOnly',
    ],
}
```

---

### ✅ QADAM 2 — Serializer yaratish (`courses/serializers.py`)

`courses` papkasida **yangi fayl** — `serializers.py` yarating:
```python
from rest_framework import serializers
from .models import Course


class CourseSerializer(serializers.ModelSerializer):
    # created_by'ni ID emas, username ko'rinishida chiqaramiz (o'qishga qulay):
    created_by = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Course
        fields = ['id', 'title', 'description',
                  'created_by', 'created_at', 'updated_at']
        read_only_fields = ['created_by', 'created_at', 'updated_at']
```

> **ModelSerializer** — modelga qarab maydonlarni o'zi tayyorlaydi. Biz faqat
> qaysi maydonlar kerakligini (`fields`) aytamiz.

---

### ✅ QADAM 3 — API view'lar (`courses/api_views.py`)

`courses` papkasida **yangi fayl** — `api_views.py` yarating:
```python
from rest_framework import generics
from .models import Course
from .serializers import CourseSerializer


class CourseListCreateAPI(generics.ListCreateAPIView):
    """
    GET  -> barcha kurslar ro'yxati (JSON)
    POST -> yangi kurs qo'shish
    """
    queryset = Course.objects.all().order_by('-created_at')
    serializer_class = CourseSerializer

    def perform_create(self, serializer):
        # kurs qo'shilganda created_by'ni avtomatik joriy user qilamiz
        serializer.save(created_by=self.request.user)


class CourseDetailAPI(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    -> bitta kurs
    PUT/PATCH -> o'zgartirish
    DELETE -> o'chirish
    """
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
```

> `ListCreateAPIView` va `RetrieveUpdateDestroyAPIView` — DRF'ning tayyor
> "generic" view'lari. Ular GET/POST/PUT/DELETE'ni o'zi bajaradi.

---

### ✅ QADAM 4 — API URL'lari (`courses/urls.py`)

Mavjud `courses/urls.py` ga API yo'llarini qo'shing:
```python
from django.urls import path
from . import views
from . import api_views          # <-- qo'shing

urlpatterns = [
    path('', views.course_list, name='course_list'),
    path('create/', views.course_create, name='course_create'),

    # ===== API (yangi) =====
    path('api/courses/',
         api_views.CourseListCreateAPI.as_view(),
         name='api_course_list'),
    path('api/courses/<int:pk>/',
         api_views.CourseDetailAPI.as_view(),
         name='api_course_detail'),
]
```

---

### ✅ QADAM 5 — Migratsiya shart emas, lekin ishga tushiring

DRF yangi model qo'shmaydi, shuning uchun migratsiya kerak emas. Faqat:
```bash
python manage.py runserver
```

---

## ✅ O'ZINGIZNI TEKSHIRING

Serverni ishga tushiring va brauzerda tekshiring:

1. **`/courses/api/courses/`** ga kiring →
   - Kurslar **JSON** ko'rinishida chiqadi.
   - Yuqorida DRF'ning chiroyli **Browsable API** sahifasi ko'rinadi.
   - Status: **200 OK**.

2. **Yangi kurs qo'shish** (avval login qiling):
   - `/courses/api/courses/` pastidagi forma orqali `title` kiritib "POST" bosing.
   - Status: **201 Created**.
   - `created_by` avtomatik siz bo'lasiz.

3. **Xatoni sinang:** `title` ni bo'sh qoldirib POST qiling →
   - Status: **400 Bad Request**, xato izohi JSON'da chiqadi.

4. **Bitta kurs:** `/courses/api/courses/1/` →
   - GET (ko'rish), PUT/PATCH (o'zgartirish), DELETE (o'chirish) ishlaydi.

5. **Login qilmagan holda POST** qilib ko'ring →
   - Status: **403** (yoki login sahifasi) — chunki yozish faqat login'ga ochiq.

Agar `/courses/api/courses/` da chiroyli sahifa emas, oddiy JSON chiqsa —
`settings.py` da `'rest_framework'` INSTALLED_APPS ga qo'shilganini tekshiring.

---

## 💡 Uy vazifasi
1. Serializerga kurs **tavsifi uzunligini** tekshiruvchi validatsiya qo'shing
   (masalan, `title` kamida 3 harf bo'lsin).
2. API'ni faqat login qilganlarga to'liq yoping (`IsAuthenticated`).
3. `accounts` app uchun ham oddiy API yasab ko'ring (masalan, profil ma'lumoti).
