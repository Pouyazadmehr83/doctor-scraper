# 🩺 Doctor Scraper | اسکرپر پزشکان تبریز

A **web scraping project** built with **Python** to collect and store information about doctors in **Tabriz**.  
این پروژه با پایتون نوشته شده و اطلاعات پزشکان تبریز را از وب جمع‌آوری کرده و در دیتابیس ذخیره می‌کند.  

---

## ✨ Features | ویژگی‌ها
- 🌐 دریافت اطلاعات پزشکان تبریز از وب‌سایت‌ها
- 💾 ذخیره‌سازی داده‌ها در دیتابیس (SQLite / سایر دیتابیس‌ها)
- 🔍 استخراج اطلاعات مهم مانند:
  - نام پزشک
  - تخصص
  - آدرس
  - شماره تماس
- ⚡ امکان توسعه برای سایر شهرها یا وبسایت‌ها

---

## 🛠 Technologies Used | تکنولوژی‌های استفاده‌شده
- **Python 3**
- **Requests** برای ارسال درخواست‌های HTTP
- **BeautifulSoup / lxml** برای پردازش HTML
- **SQLite3** برای ذخیره‌سازی داده‌ها

---

## 📦 Installation & Run | نصب و اجرا

### Prerequisites | پیش‌نیازها
- Python 3.8 یا بالاتر
- pip

### Steps | مراحل
```bash
# 1. Clone the repository | کلون کردن ریپو
git clone https://github.com/Pouyazadmehr83/doctor-scraper.git
cd doctor-scraper

# 2. Install dependencies | نصب وابستگی‌ها
pip install -r requirements.txt

# 3. Run the scraper | اجرای اسکریپر
python scraper.py
