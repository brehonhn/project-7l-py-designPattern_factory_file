# File Editor System – Factory Design Pattern (Python)

این پروژه یک سیستم مدیریت فایل ساده را پیاده‌سازی می‌کند که از **Factory Method** برای ایجاد ویرایش‌گرهای مناسب بر اساس نوع فایل استفاده می‌کند.  
به این ترتیب برنامه می‌تواند انواع مختلف فایل‌ها (JSON، XML، ...) را مدیریت کند بدون اینکه نیاز باشد کد اصلی برنامه تغییر کند.

---

## 📌 هدف پروژه
- جداسازی منطق ساخت ویرایش‌گر فایل از منطق برنامه‌ی اصلی
- افزودن انواع جدید فایل‌ها بدون تغییر در کدهای دیگر
- رعایت اصل **Open/Closed Principle (OCP)** در طراحی شی‌ءگرا
- استفادهٔ عملی از **Factory Method Design Pattern**

---

## 🏗 ساختار پروژه

project/
│
├── files/
│ ├── data.json
│ ├── data.xml
│
├── FileEditor.py # کلاس پایه (Abstract Product)
├── JsonFileEditor.py # ویرایش‌گر JSON
├── XmlFileEditor.py # ویرایش‌گر XML
├── FileEditorFactory.py # کارخانه ساخت ویرایش‌گر مناسب
│
├── main.py # کد اصلی برنامه (Client)
└── README.md # مستندات پروژه


---

## 🧠 ایدهٔ الگوی Factory در این پروژه

به‌جای اینکه برنامه تصمیم بگیرد چه نوع ویرایش‌گری باید ساخته شود،  
این مسئولیت به یک **Factory** داده شده است:

```python
from FileEditorFactory import FileEditorFactory

editor = FileEditorFactory.create_editor("files/data.json")
editor.open()
editor.edit(author="Ali")
editor.save()
