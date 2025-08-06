#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Jul 27 14:28:16 2025
@author: pouyi
"""

import requests
from bs4 import BeautifulSoup
import sqlite3
from contextlib import closing

def create_database():
    """تابع ایجاد پایگاه داده و جدول"""
    with closing(sqlite3.connect('doctors.db')) as conn:
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS doctors (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                specialty TEXT,
                address TEXT,
                rating INTEGER,
                stars_percent INTEGER,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        conn.commit()

def save_to_database(doctor_data):
    """تابع ذخیره اطلاعات در دیتابیس"""
    with closing(sqlite3.connect('doctors.db')) as conn:
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO doctors (name, specialty, address, rating, stars_percent)
            VALUES (?, ?, ?, ?, ?)
        ''', (
            doctor_data['name'],
            doctor_data['specialty'],
            doctor_data['address'],
            doctor_data['rating'],
            doctor_data['stars_percent']
        ))
        conn.commit()

def scrape_doctors():
    """تابع اصلی scraping"""
    response = requests.get("https://nobat.ir/find/city-9/")
    soup = BeautifulSoup(response.text, "html.parser")
    doctor_cards = soup.find_all("a", class_="doctor-ui")

    doctors = []
    
    for card in doctor_cards:
        try:
            name = card.find("h2", class_="doctor-ui-name").text.strip()
        except AttributeError:
            name = "نام یافت نشد"
        
        try:
            specialty = card.find("span", class_="doctor-ui-specialty").text.strip()
        except AttributeError:
            specialty = "تخصص یافت نشد"
        
        try:
            address = card.find("span", class_="doctor-ui-address").text.strip()
        except AttributeError:
            address = "آدرس یافت نشد"
        
        try:
            rating_div = card.find("div", class_="doctor-ui-rating")
            if rating_div:
                rating_text = rating_div.find("span").text.strip()
                rating_num = ''.join(filter(str.isdigit, rating_text))
                rating = int(rating_num) if rating_num else 0
            else:
                rating = 0
        except (AttributeError, ValueError):
            rating = 0

        try:
            stars_div = card.find("div", class_="stars-value")
            stars_percent = int(stars_div['style'].split(':')[1].strip('% ;')) if stars_div else 0
        except (AttributeError, ValueError, KeyError):
            stars_percent = 0

        doctor_data = {
            'name': name,
            'specialty': specialty,
            'address': address,
            'rating': rating,
            'stars_percent': stars_percent
        }
        
        doctors.append(doctor_data)
        print(f"ذخیره پزشک: {name}")
        
        # ذخیره در دیتابیس
        save_to_database(doctor_data)
    
    return doctors

if __name__ == "__main__":
    # ایجاد دیتابیس و جدول
    create_database()
    
    # شروع scraping و ذخیره در دیتابیس
    doctors = scrape_doctors()
    print(f"تعداد {len(doctors)} پزشک با موفقیت ذخیره شدند.")