# 📰 5-o'quvchi – Yangiliklar Portali

## Loyiha haqida
- Yangiliklar **faqat admin panel** orqali qo'shiladi
- Saytda faqat ko'rish va izoh yozish mumkin
- **Slug** sarlavhadan avtomatik yaratiladi
- O'zbek harflari ham to'g'ri slug ga aylantiriladi

---

## ⚡ Tezkor ishga tushirish

```bash
# 1. O'rnatish
pip install -r requirements.txt

# 2. Avtomatik setup (migratsiya + superuser + demo data)
python setup.py

# 3. Serverni ishga tushirish
python manage.py runserver
```

---

## 🌐 Sayt manzillari

| Sahifa | URL |
|--------|-----|
| Bosh sahifa | http://127.0.0.1:8000/ |
| Yangilik | http://127.0.0.1:8000/news/slug-nomi/ |
| Kategoriya | http://127.0.0.1:8000/category/slug/ |
| **Admin Panel** | http://127.0.0.1:8000/admin/ |

---

## 🔐 Admin Panel

```
Login: admin
Parol: admin1234
```

Admin panelda nima qilish mumkin:
- ✅ **Category** qo'shish / tahrirlash / o'chirish
- ✅ **News** qo'shish / tahrirlash / o'chirish (rasm bilan)
- ✅ **Comment** tasdiqlash / bekor qilish / o'chirish
- ✅ Slug avtomatik yaratiladi (tahrirlash kerak emas)

---

## 📁 Loyiha tuzilmasi

```
news_portal/
├── manage.py
├── setup.py           ← Bir marta ishga tushirish
├── requirements.txt
├── news_portal/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── news/
    ├── models.py      ← Category, News, Comment + slug auto
    ├── views.py       ← Faqat ko'rish (qo'shish yo'q)
    ├── forms.py       ← Faqat CommentForm
    ├── admin.py       ← To'liq admin
    ├── urls.py
    └── templates/news/
        ├── base.html
        ├── home.html
        ├── news_detail.html
        └── category_detail.html
```

---

## 🔧 Qo'lda superuser yaratish

```bash
python manage.py createsuperuser
```
