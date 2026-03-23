#!/usr/bin/env python
"""
Loyihani bir marta ishga tushirish skripti.
Migratsiya va superuser avtomatik yaratiladi.
"""
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'news_portal.settings')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
django.setup()

from django.core.management import call_command
from django.contrib.auth import get_user_model

print("=" * 50)
print("  5-o'quvchi Yangiliklar Portali – Setup")
print("=" * 50)

# Migratsiya
print("\n[1/3] Migratsiya bajarilmoqda...")
call_command('makemigrations', 'news', verbosity=0)
call_command('migrate', verbosity=0)
print("  ✅ Migratsiya tayyor!")

# Superuser
print("\n[2/3] Superuser tekshirilmoqda...")
User = get_user_model()
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser(
        username='admin',
        email='admin@5oquvchi.uz',
        password='admin1234'
    )
    print("  ✅ Superuser yaratildi!")
    print("     👤 Login:    admin")
    print("     🔑 Parol:    admin1234")
else:
    print("  ℹ️  Superuser allaqachon mavjud (admin / admin1234)")

# Demo data
print("\n[3/3] Demo ma'lumotlar tekshirilmoqda...")
from news.models import Category, News
if not Category.objects.exists():
    cats = [
        Category(name="Texnologiya", description="IT va texnologiya yangiliklari"),
        Category(name="Sport",       description="Sport yangiliklari"),
        Category(name="Iqtisodiyot", description="Moliya va biznes"),
        Category(name="Siyosat",     description="Mahalliy va xalqaro siyosat"),
        Category(name="Madaniyat",   description="San'at va madaniyat"),
    ]
    for cat in cats:
        cat.save()
    print("  ✅ 5 ta demo kategoriya yaratildi!")

    News.objects.create(
        title="Django 5.0 chiqdi – yangi imkoniyatlar",
        content="Django 5.0 versiyasi yangi imkoniyatlar bilan chiqdi. Bu versiyada ko'plab yangiliklar mavjud bo'lib, dasturchilar uchun juda qulay bo'ldi.\n\nAdmin paneli yanada takomillashtirildi, slug avtomatik generatsiya qilinadi va boshqa ko'plab yaxshilanishlar amalga oshirildi.",
        category=cats[0],
        author="Admin"
    )
    print("  ✅ 1 ta demo yangilik yaratildi!")
else:
    print("  ℹ️  Ma'lumotlar allaqachon mavjud")

print("\n" + "=" * 50)
print("  🚀 Hammasi tayyor!")
print("  python manage.py runserver")
print("  Sayt:  http://127.0.0.1:8000/")
print("  Admin: http://127.0.0.1:8000/admin/")
print("  Login: admin | Parol: admin1234")
print("=" * 50)
