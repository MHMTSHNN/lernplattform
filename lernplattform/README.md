# 🏥 Lernplattform — Django REST API

Medi Know tarzı sağlık eğitim platformu.  
Angular + Django + AWS stack için hazırlanmış backend.

---

## 📁 Proje Yapısı

```
lernplattform/
├── lernplattform/          # Django proje ayarları
│   ├── settings.py
│   └── urls.py
├── users/                  # Kullanıcı yönetimi + JWT auth
├── courses/                # Kurslar, modüller, dersler
├── quizzes/                # Sınavlar ve sonuçlar
├── progress/               # İlerleme takibi
├── manage.py
└── requirements.txt
```

---

## 🚀 Kurulum

```bash
# 1. Sanal ortam
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate

# 2. Bağımlılıklar
pip install -r requirements.txt

# 3. Veritabanı
python manage.py makemigrations
python manage.py migrate

# 4. Admin kullanıcı
python manage.py createsuperuser

# 5. Çalıştır
python manage.py runserver
```

---

## 🔌 API Endpoints

### Auth
| Method | URL | Açıklama |
|--------|-----|----------|
| POST | `/api/auth/register/` | Kayıt ol |
| POST | `/api/auth/login/` | Giriş yap → JWT token |
| POST | `/api/auth/token/refresh/` | Token yenile |
| GET/PUT | `/api/auth/me/` | Profilimi gör/güncelle |

### Courses
| Method | URL | Açıklama |
|--------|-----|----------|
| GET | `/api/courses/` | Tüm kurslar (filtrele: ?category=tip&level=beginner&search=kalp) |
| POST | `/api/courses/` | Yeni kurs oluştur (eğitmen) |
| GET | `/api/courses/<slug>/` | Kurs detayı (modüller + dersler) |
| POST | `/api/courses/<slug>/enroll/` | Kursa kayıt ol |
| GET | `/api/courses/my-enrollments/` | Kayıtlı olduğum kurslar |
| GET | `/api/courses/categories/` | Kategoriler |

### Quizzes
| Method | URL | Açıklama |
|--------|-----|----------|
| GET | `/api/quizzes/<id>/` | Quiz sorularını getir |
| POST | `/api/quizzes/<id>/submit/` | Cevapları gönder → skor al |
| GET | `/api/quizzes/my-attempts/` | Geçmiş denemelerim |

### Progress
| Method | URL | Açıklama |
|--------|-----|----------|
| POST | `/api/progress/lessons/<id>/complete/` | Dersi tamamlandı işaretle |
| GET | `/api/progress/courses/<slug>/` | Kursdaki % ilerleme |

---

## 📖 Swagger Dokümantasyonu

```
http://localhost:8000/api/docs/
```

---

## 🔐 Authentication

JWT Bearer Token kullanılır:

```bash
# 1. Login
curl -X POST http://localhost:8000/api/auth/login/ \
  -d '{"username":"admin","password":"admin"}' \
  -H "Content-Type: application/json"

# Response: {"access": "eyJ...", "refresh": "eyJ..."}

# 2. Token ile istek
curl http://localhost:8000/api/courses/ \
  -H "Authorization: Bearer eyJ..."
```

---

## 🏗️ Veri Modeli

```
User
 └── Enrollment ──→ Course
                     └── Module
                          └── Lesson ──→ Quiz
                                          └── Question
                                               └── Choice
LessonProgress (User × Lesson)
QuizAttempt    (User × Quiz)
```

---

## 💡 Interview İçin Önemli Noktalar

- **Custom User Model** — AbstractUser ile genişletildi
- **JWT Auth** — djangorestframework-simplejwt
- **Permission sistemi** — IsTeacherOrReadOnly custom permission
- **Filtreleme** — ?category=, ?level=, ?search=
- **Swagger** — drf-spectacular ile otomatik API dokümantasyonu
- **bulk_create** — quiz cevapları toplu kaydediliyor (performans)
- **select_related / prefetch_related** — N+1 query önlendi
