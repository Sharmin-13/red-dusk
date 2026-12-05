from __future__ import annotations

import html
import json
import logging
import math
import random
import secrets
import string
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any

import aiosqlite

from config import DATABASE_PATH, DEFAULT_LANGUAGE, INITIAL_ADMIN_IDS

DB_PATH = str(DATABASE_PATH)
LOGGER = logging.getLogger(__name__)
RESOURCE_FIELDS = frozenset({"money", "oil", "steel", "aluminum"})
EDITABLE_RESOURCE_FIELDS = RESOURCE_FIELDS | frozenset(
    {"tax_income", "export_income", "satisfaction"}
)


def set_database_path(path: str | Path) -> None:
    """Override the database path (primarily for tests and migration tools)."""

    global DB_PATH
    DB_PATH = str(path)
SIDE_GENERIC = {"ناتو":"NATO General","پیمان مسکو":"Moscow Pact General","پیمان شانگهای":"Shanghai Pact General"}
SIDE_LOCKED = {"ایالات متحده آمریکا","بریتانیا","فرانسه","ایتالیا","اسپانیا","آلمان","ترکیه","یونان","نروژ","اتحاد جماهیر شوروی","چکسلواکی","یوگسلاوی","جمهوری خلق چین","کره شمالی","ایران"}
PARLIAMENT = {"اتحاد جماهیر شوروی":"شورای عالی: یکپارچگی، تولید انبوه، قفل ایدئولوژیک","ایالات متحده آمریکا":"کنگره: انعطاف سیاسی، توازن قدرت، بن‌بست حزبی","جمهوری خلق چین":"کنگره خلق: برنامه‌ریزی بلندمدت، مناطق ویژه اقتصادی","اسرائیل":"کنست: ملی‌گرایی، ائتلاف دفاعی، شکنندگی ائتلاف","ایران":"مجلس شورای اسلامی: مطیع رهبری، خودکفایی صنعتی"}
SPECIAL = {"بریتانیا":("overseas",10000000),"ایالات متحده آمریکا":("patent",15000000),"فرانسه":("luxury",12000000),"ایتالیا":("luxury",12000000),"اتحاد جماهیر شوروی":("durable",10000000),"ژاپن":("durable",10000000),"جمهوری خلق چین":("stocks",8000000),"نروژ":("stocks",8000000),"عربستان سعودی":("oilex",20000000),"ایران":("oilex",20000000),"عراق":("oilex",20000000)}
OPEC_MEMBERS = ["ایران", "عربستان سعودی", "عراق", "امارات", "ونزوئلا", "قطر"]
MEDIA_KEYS = [("march_land_nato","لشکرکشی زمینی ناتو"),("march_sea_nato","لشکرکشی دریایی ناتو"),("march_air_nato","لشکرکشی هوایی ناتو"),("march_land_moscow","لشکرکشی زمینی مسکو"),("march_sea_moscow","لشکرکشی دریایی مسکو"),("march_air_moscow","لشکرکشی هوایی مسکو"),("march_land_shanghai","لشکرکشی زمینی شانگهای"),("march_sea_shanghai","لشکرکشی دریایی شانگهای"),("march_air_shanghai","لشکرکشی هوایی شانگهای"),("missile_attack","موشک عمومی"),("md_custom","➕ کلید دلخواه")]
COUNTRIES = [("ایالات متحده آمریکا","ناتو","لیبرالیستی",20,30,25),("بریتانیا","ناتو","لیبرالیستی",3,5,15),("فرانسه","ناتو","مختلط",3,5,15),("ایتالیا","ناتو","لیبرالیستی",3,5,10),("اسپانیا","ناتو","لیبرالیستی",3,5,3),("آلمان","ناتو","مختلط",3,20,15),("ترکیه","ناتو","مختلط",3,5,3),("یونان","ناتو","مختلط",3,5,3),("نروژ","ناتو","مختلط",30,5,3),("اتحاد جماهیر شوروی","پیمان مسکو","سوسیالیستی",20,30,20),("چکسلواکی","پیمان مسکو","سوسیالیستی",3,5,3),("یوگسلاوی","پیمان مسکو","سوسیالیستی",3,5,3),("جمهوری خلق چین","پیمان شانگهای","مختلط",20,30,25),("کره شمالی","پیمان شانگهای","سوسیالیستی",3,5,3),("ایران","پیمان شانگهای","مختلط",35,15,10),("کانادا","ناتو","مختلط",10,10,10),("سوئد","بی‌طرف","مختلط",3,5,3),("اسرائیل","بی‌طرف","مختلط",3,15,10),("ژاپن","ناتو","مختلط",10,10,15),("عربستان سعودی","بی‌طرف","مختلط",35,3,3),("عراق","بی‌طرف","مختلط",30,3,3),("هند","بی‌طرف","مختلط",10,20,10),("کره جنوبی","ناتو","مختلط",10,10,10),("مصر","ناتو","مختلط",3,5,3),("سپاه پاسداران","پیمان شانگهای","مختلط",3,5,3),("امارات","ناتو","مختلط",3,5,3),("اندونزی","پیمان شانگهای","مختلط",3,5,3),("آفریقای جنوبی","ناتو","مختلط",3,5,3),("لهستان","ناتو","مختلط",3,5,10),("ویتنام","پیمان شانگهای","سوسیالیستی",3,5,3),("استرالیا","ناتو","لیبرالیستی",10,10,10),("پاکستان","ناتو","مختلط",3,5,5)]
COUNTRY_NAMES_EN = {
    "ایالات متحده آمریکا": "United States", "بریتانیا": "United Kingdom",
    "فرانسه": "France", "ایتالیا": "Italy", "اسپانیا": "Spain",
    "آلمان": "Germany", "ترکیه": "Turkey", "یونان": "Greece",
    "نروژ": "Norway", "اتحاد جماهیر شوروی": "Soviet Union",
    "چکسلواکی": "Czechoslovakia", "یوگسلاوی": "Yugoslavia",
    "جمهوری خلق چین": "People's Republic of China", "کره شمالی": "North Korea",
    "ایران": "Iran", "کانادا": "Canada", "سوئد": "Sweden",
    "اسرائیل": "Israel", "ژاپن": "Japan", "عربستان سعودی": "Saudi Arabia",
    "عراق": "Iraq", "هند": "India", "کره جنوبی": "South Korea",
    "مصر": "Egypt", "سپاه پاسداران": "Revolutionary Guard",
    "امارات": "United Arab Emirates", "اندونزی": "Indonesia",
    "آفریقای جنوبی": "South Africa", "لهستان": "Poland",
    "ویتنام": "Vietnam", "استرالیا": "Australia", "پاکستان": "Pakistan",
}


def country_label(country: str, language: str = "fa") -> str:
    return COUNTRY_NAMES_EN.get(country, country) if language == "en" else country
BUILDINGS = {
 "refinery":{"cost_money":50000000,"cost_steel":10,"energy":0},
 "steel":{"cost_money":75000000,"cost_steel":0,"energy":1500},
 "aluminum":{"cost_money":65000000,"cost_steel":15,"energy":2500},
 "engineer":{"levels":{1:(20000000,5,0),2:(35000000,10,0),3:(50000000,15,0),4:(70000000,20,0),5:(90000000,25,0)}},
 "aviation":{"levels":{1:(25000000,5,0,10,1),2:(40000000,10,5,15,2),3:(60000000,15,10,20,3),4:(85000000,20,15,25,4),5:(120000000,30,25,35,5)}},
 "bank":{"levels":{1:(30000000,5,0),2:(50000000,10,0),3:(75000000,15,0),4:(110000000,20,0),5:(160000000,30,0)}}}
BANK_BENEFITS = {1:"+10% افزایش راندمان درآمد مالیات کشور",2:"وام 100M$ با بازپرداخت 2 نوبته",3:"مصونیت 20% صادرات در تحریم",4:"5% سود نقدی در هر نوبت (صلح)",5:"10% تخفیف ساخت تسلیحات"}
BANK_BENEFITS_EN = {1:"+10% tax-income efficiency",2:"$100M loan repaid over 2 turns",3:"20% of exports survive sanctions",4:"5% treasury interest each peaceful turn",5:"10% unit-construction discount"}
PERSONNEL_CATS = ["شبه نظامیان","سربازان وظیفه","اسنایپر","یگان ویژه","نیرو نخبه"]
PERSONNEL_EN = {"شبه نظامیان":"Militia","سربازان وظیفه":"Conscripts","اسنایپر":"Snipers","یگان ویژه":"Special forces","نیرو نخبه":"Elite forces"}
PER_DESC = {"شبه نظامیان":"نیروهای غیررسمی و محلی","سربازان وظیفه":"پیاده‌نظام اصلی برای دفاع و تصرف","اسنایپر":"تیرانداز دوردست، جزو نیروهای ویژه","یگان ویژه":"نفوذ، کمین، خرابکاری","نیرو نخبه":"واحدهای برتر برای ضربات سرنوشت‌ساز"}
CATS = {"g":("🪖","نیروی زمینی"),"d":("🛡","پدافند هوایی"),"a":("✈️","نیروی هوایی"),"s":("🌊","نیروی دریایی"),"m":("🚀","موشکی و مهمات")}
CAT_HEADERS = {"g":"⚜️تجهیزات زمینی⚜️","d":"🛡تجهیزات پدافندی🛡","a":"💢تجهیزات هوایی💢","s":"تجهیزات دریایی🌊","m":"🌟تجهیزات موشکی🌟"}
CAT_HEADERS_EN = {"g":"⚜️ Ground equipment ⚜️","d":"🛡 Air-defense equipment 🛡","a":"💢 Air equipment 💢","s":"🌊 Naval equipment 🌊","m":"🌟 Missiles and munitions 🌟"}
DEFAULT_TYPE = {"g":"واحد","d":"سامانه","a":"فروند","s":"واحد","m":"موشک"}
UNIT_TYPE = {
"T-72B":"تانک","T-80UM2":"تانک","BTR-80":"نفربر","BMP-1":"نفربر","BMP-2":"نفربر","2S1 Gvozdika":"هویتزر","2S19 Msta-S":"هویتزر","BM-30 Smerch":"راکت‌انداز",
"Strela-10":"پدافند","Tunguska":"پدافند","Buk-M1":"پدافند","S-300PS":"پدافند",
"Su-30sm":"جنگنده","Su-33":"جنگنده","Su-24M":"تهاجمی","Mi-24V":"بالگرد","Tu-95":"بمب‌افکن","Il-76MD":"ترابری","Mi-8T":"بالگرد","Mi-26":"بالگرد","An-225 Mriya":"ترابری","Ka-27PL":"بالگرد",
"Admiral Kuznetsov":"ناو","Slava-class":"رزم‌ناو","Krivak I-class":"ناوچه","Sovremenny-class":"ناوشکن","Akula-class":"زیردریایی",
"R-77":"موشک","KAB-500L":"بمب","KAB-1500L":"بمب","Kh-29T":"موشک","Kh-59M":"موشک","Shahab-3":"موشک","Noor":"موشک",
"M1A2 Abrams":"تانک","M2A2 Bradley":"نفربر","Cougar H 4x4":"خودرو","HMMWV TOW":"خودرو","M109A6 Paladin":"هویتزر","Hawkeye SRT":"هویتزر","M551 Sheridan":"تانک",
"Avenger":"پدافند","Patriot PAC-2":"پدافند",
"F-14A Tomcat":"جنگنده","F-15C Eagle":"جنگنده","F-16C Block50":"جنگنده","F-111F":"تهاجمی","AH-1Z Viper":"بالگرد","B-52H":"بمب‌افکن","C-17A":"ترابری","CH-47D Chinook":"بالگرد","Stealth Black Hawk":"بالگرد","SH-60B":"بالگرد",
"USS Enterprise":"ناو","Ticonderoga-class":"رزم‌ناو","Arleigh Burke-class":"ناوشکن","Los Angeles 688i":"زیردریایی",
"AIM-120B":"موشک","AIM-54A Phoenix":"موشک","AGM-65B":"موشک","AGM-130":"موشک","GBU-16":"بمب","GBU-31 JDAM":"بمب","GBU-28":"بمب",
"Type 96A":"تانک","Type 99":"تانک","ZBD-04":"نفربر","WZ-551":"نفربر","ZSD-89A":"خودرو","PLZ-05":"هویتزر",
"HQ-7":"پدافند","HQ-16":"پدافند","HQ-9":"پدافند","JY-27A":"رادار",
"J-10A":"جنگنده","J-16":"جنگنده","JH-7A":"بمب‌افکن","H-6K":"بمب‌افکن","Z-9":"بالگرد","Il-76MD CN":"ترابری",
"Type 052":"ناوشکن","Type 054A":"ناوچه","Type 093":"زیردریایی","Type 039":"زیردریایی",
"PL-12":"موشک","KD-88":"موشک","KAB-500L CN":"بمب","KAB-1500L CN":"بمب","Kh-29T CN":"موشک",
"LAV III":"نفربر","CF-18 Hornet":"جنگنده","Challenger 2":"تانک","Eurofighter":"جنگنده","AMX Leclerc":"تانک","Mirage 2000":"جنگنده","Leopard 2A5":"تانک","PzH 2000":"هویتزر","C1 Ariete":"تانک","A129 Mangusta":"بالگرد","Ula-class":"زیردریایی","NASAMS":"پدافند","JAS 39 Gripen":"جنگنده","Strf 90 CV90":"نفربر","Merkava Mk 3":"تانک","Arrow 2":"پدافند","Type 90 MBT":"تانک","Mitsubishi F-2":"جنگنده","M-84A3":"تانک","2S7 Pion":"هویتزر",
"M60A3":"تانک","M113A3":"نفربر","F-5E":"جنگنده","AH-1F Cobra":"بالگرد","T-72M1":"تانک","BTR-70":"نفربر","MiG-21bis":"جنگنده","Mi-24D":"بالگرد","Type 59D":"تانک","Type 63":"نفربر","F-7MG":"جنگنده","Z-9G":"بالگرد"}
UNITS = {
"T-72B":("اتحاد جماهیر شوروی",22500000,12.5,0,150,0,5,0,0,"g","تانک اصلی میدان نبرد"),
"T-80UM2":("اتحاد جماهیر شوروی",32500000,15,0,200,0,5,0,0,"g","تانک پرسرعت با دید حرارتی"),
"BTR-80":("اتحاد جماهیر شوروی",7500000,5,0,75,0,5,0,0,"g","نفربر چرخ‌دار آبی‌خاکی"),
"BMP-1":("اتحاد جماهیر شوروی",6000000,5,0,75,0,5,0,0,"g","خودرو رزمی پیاده‌نظام"),
"BMP-2":("اتحاد جماهیر شوروی",10000000,7.5,0,90,0,5,0,0,"g","خودرو رزمی با توپ 30"),
"2S1 Gvozdika":("اتحاد جماهیر شوروی",2500000,2,0,20,0,1,0,0,"g","هویتزر خودکشش 122"),
"2S19 Msta-S":("اتحاد جماهیر شوروی",5000000,3,0,25,0,1,0,0,"g","هویتزر خودکشش 152"),
"BM-30 Smerch":("اتحاد جماهیر شوروی",1500000,1.2,0,15,0,1,0,0,"g","راکت‌انداز چندگانه سنگین"),
"Strela-10":("اتحاد جماهیر شوروی",6000000,1.5,0,100,100,1,0,0,"d","پدافند کوتاه‌برد"),
"Tunguska":("اتحاد جماهیر شوروی",12000000,2.5,0,180,180,1,0,0,"d","پدافند توپ و موشک"),
"Buk-M1":("اتحاد جماهیر شوروی",14000000,3.5,0,250,250,1,0,0,"d","پدافند میان‌برد"),
"S-300PS":("اتحاد جماهیر شوروی",27000000,5.5,0,550,550,1,0,0,"d","پدافند دوربرد"),
"Su-30sm":("اتحاد جماهیر شوروی",32000000,0,7,85,0,1,3,2,"a","جنگنده چندمنظوره برتری هوایی"),
"Su-33":("اتحاد جماهیر شوروی",30000000,0,7,85,0,1,4,1,"a","جنگنده ناونشین"),
"Su-24M":("اتحاد جماهیر شوروی",18000000,0,6,75,0,1,4,2,"a","سرکوب پدافند"),
"Mi-24V":("اتحاد جماهیر شوروی",8000000,0,3,55,0,1,2,2,"a","بالگرد تهاجمی و ترابری"),
"Tu-95":("اتحاد جماهیر شوروی",75000000,0,20,700,0,1,3,7,"a","بمب‌افکن راهبردی"),
"Il-76MD":("اتحاد جماهیر شوروی",35000000,0,12,250,0,1,1,5,"a","ترابری نظامی"),
"Mi-8T":("اتحاد جماهیر شوروی",4000000,0,2,35,0,1,0,0,"a","بالگرد ترابری"),
"Mi-26":("اتحاد جماهیر شوروی",12000000,0,5,120,0,1,1,5,"a","بالگرد ترابری سنگین"),
"An-225 Mriya":("اتحاد جماهیر شوروی",120000000,0,35,800,0,1,1,6,"a","ترابری فوق‌سنگین"),
"Ka-27PL":("اتحاد جماهیر شوروی",6000000,1.8,0,45,0,1,0,0,"a","بالگرد ضدزیردریایی"),
"Admiral Kuznetsov":("اتحاد جماهیر شوروی",75000000,200,0,500,0,1,0,0,"s","ناو هواپیمابر"),
"Slava-class":("اتحاد جماهیر شوروی",18000000,60,0,250,0,1,0,0,"s","رزم‌ناو موشک‌انداز"),
"Krivak I-class":("اتحاد جماهیر شوروی",3000000,20,0,120,0,1,0,0,"s","ناوچه ضدزیردریایی"),
"Sovremenny-class":("اتحاد جماهیر شوروی",35000000,70,0,250,0,1,0,0,"s","ناوشکن موشک‌انداز"),
"Akula-class":("اتحاد جماهیر شوروی",40000000,60,0,50,0,1,0,0,"s","زیردریایی هسته‌ای"),
"R-77":("اتحاد جماهیر شوروی",3500000,2.5,0,0,0,10,0,0,"m","موشک هوا به هوا رادار فعال"),
"KAB-500L":("اتحاد جماهیر شوروی",700000,1,0,0,0,10,0,0,"m","بمب هدایت لیزری"),
"KAB-1500L":("اتحاد جماهیر شوروی",1500000,2.5,0,0,0,10,0,0,"m","بمب لیزری سنگرشکن"),
"Kh-29T":("اتحاد جماهیر شوروی",4000000,2.5,0,0,0,10,0,0,"m","موشک هوا به زمین تلویزیونی"),
"Kh-59M":("اتحاد جماهیر شوروی",6000000,3,0,0,0,10,0,0,"m","موشک دورایستا"),
"Shahab-3":("ایران",6000000,1.5,0,20,0,1,0,0,"m","موشک بالستیک میان‌برد"),
"Noor":("ایران",1500000,1,0,10,0,2,0,0,"m","موشک کروز ضدکشتی"),
"M1A2 Abrams":("ایالات متحده آمریکا",10000000,4.5,0,35,0,5,0,0,"g","تانک اصلی میدان نبرد"),
"M2A2 Bradley":("ایالات متحده آمریکا",3500000,2,0,20,0,5,0,0,"g","نفربر شنی‌دار رزمی"),
"Cougar H 4x4":("ایالات متحده آمریکا",800000,0.8,0,10,0,5,0,0,"g","خودرو زرهی ضد مین"),
"HMMWV TOW":("ایالات متحده آمریکا",400000,0.3,0,8,0,5,0,0,"g","خودرو ضد تانک"),
"M109A6 Paladin":("ایالات متحده آمریکا",5500000,3,0,25,0,1,0,0,"g","هویتزر خودکشش 155"),
"Hawkeye SRT":("ایالات متحده آمریکا",1800000,1,0,12,0,1,0,0,"g","هویتزر سبک هوابرد"),
"M551 Sheridan":("ایالات متحده آمریکا",2000000,1.5,0,20,0,5,0,0,"g","تانک سبک هوابرد"),
"Avenger":("ایالات متحده آمریکا",7000000,1.5,0,120,120,1,0,0,"d","پدافند کوتاه‌برد چرخ‌دار"),
"Patriot PAC-2":("ایالات متحده آمریکا",30000000,6,0,500,500,1,0,0,"d","پدافند دوربرد ضد بالستیک"),
"F-14A Tomcat":("ایالات متحده آمریکا",28000000,0,8,90,0,1,4,2,"a","رهگیر ناونشین"),
"F-15C Eagle":("ایالات متحده آمریکا",30000000,0,8,80,0,1,3,1,"a","جنگنده برتری هوایی"),
"F-16C Block50":("ایالات متحده آمریکا",22000000,0,6,60,0,1,2,1,"a","چندمنظوره و سرکوب پدافند"),
"F-111F":("ایالات متحده آمریکا",25000000,0,7,85,0,1,4,2,"a","تهاجمی نفوذی"),
"AH-1Z Viper":("ایالات متحده آمریکا",15000000,0,4,50,0,1,2,2,"a","بالگرد تهاجمی"),
"B-52H":("ایالات متحده آمریکا",70000000,0,20,650,0,1,3,5,"a","بمب‌افکن راهبردی سنگین"),
"C-17A":("ایالات متحده آمریکا",55000000,0,15,350,0,1,1,3,"a","ترابری سنگین"),
"CH-47D Chinook":("ایالات متحده آمریکا",10000000,0,5,60,0,1,1,3,"a","بالگرد ترابری سنگین"),
"Stealth Black Hawk":("ایالات متحده آمریکا",16000000,0,4,45,0,1,5,2,"a","بالگرد رادارگریز ویژه"),
"SH-60B":("ایالات متحده آمریکا",8000000,0,3,45,0,1,4,3,"a","بالگرد ضدزیردریایی"),
"USS Enterprise":("ایالات متحده آمریکا",150000000,300,0,600,0,1,0,0,"s","ناو هواپیمابر هسته‌ای"),
"Ticonderoga-class":("ایالات متحده آمریکا",35000000,80,0,800,0,1,0,0,"s","رزم‌ناو ایجیس"),
"Arleigh Burke-class":("ایالات متحده آمریکا",30000000,70,0,500,0,1,0,0,"s","ناوشکن ایجیس"),
"Los Angeles 688i":("ایالات متحده آمریکا",45000000,60,0,50,0,1,0,0,"s","زیردریایی هسته‌ای"),
"AIM-120B":("ایالات متحده آمریکا",4000000,3,0,0,0,10,0,0,"m","موشک هوا به هوا رادار فعال"),
"AIM-54A Phoenix":("ایالات متحده آمریکا",900000,1.5,0,0,0,10,0,0,"m","موشک دوربرد فینیکس"),
"AGM-65B":("ایالات متحده آمریکا",3000000,2,0,0,0,10,0,0,"m","موشک هوا به زمین تلویزیونی"),
"AGM-130":("ایالات متحده آمریکا",8000000,4,0,0,0,10,0,0,"m","موشک دورایستا سنگین"),
"GBU-16":("ایالات متحده آمریکا",600000,1,0,0,0,10,0,0,"m","بمب لیزری"),
"GBU-31 JDAM":("ایالات متحده آمریکا",800000,1.5,0,0,0,10,0,0,"m","بمب ماهواره‌ای"),
"GBU-28":("ایالات متحده آمریکا",500000,1,0,0,0,1,0,0,"m","بمب لیزری سنگرشکن"),
"Type 96A":("جمهوری خلق چین",5500000,3,0,30,0,5,0,0,"g","تانک اصلی میدان نبرد"),
"Type 99":("جمهوری خلق چین",8500000,4.5,0,40,0,5,0,0,"g","تانک نسل سوم"),
"ZBD-04":("جمهوری خلق چین",2500000,2,0,20,0,5,0,0,"g","خودرو رزمی پیاده‌نظام"),
"WZ-551":("جمهوری خلق چین",1200000,1,0,15,0,5,0,0,"g","نفربر چرخ‌دار"),
"ZSD-89A":("جمهوری خلق چین",1000000,1.2,0,18,0,5,0,0,"g","خودرو شناسایی با پهپاد"),
"PLZ-05":("جمهوری خلق چین",6000000,3,0,25,0,1,0,0,"g","هویتزر خودکشش 155"),
"HQ-7":("جمهوری خلق چین",5000000,1.5,0,100,100,1,0,0,"d","پدافند کوتاه‌برد"),
"HQ-16":("جمهوری خلق چین",12000000,2.5,0,200,200,1,0,0,"d","پدافند میان‌برد"),
"HQ-9":("جمهوری خلق چین",25000000,5,0,500,500,1,0,0,"d","پدافند دوربرد"),
"JY-27A":("جمهوری خلق چین",15000000,4,0,80,0,1,0,0,"d","رادار هشدار زودهنگام"),
"J-10A":("جمهوری خلق چین",24000000,0,5,60,0,1,2,1,"a","جنگنده چندمنظوره سبک"),
"J-16":("جمهوری خلق چین",35000000,0,7,85,0,1,3,2,"a","جنگنده سنگین چندمنظوره"),
"JH-7A":("جمهوری خلق چین",20000000,0,6,80,0,1,3,2,"a","بمب‌افکن ضدکشتی و سرکوب"),
"H-6K":("جمهوری خلق چین",50000000,0,15,400,0,1,3,4,"a","بمب‌افکن حامل کروز"),
"Z-9":("جمهوری خلق چین",6000000,0,2,40,0,1,2,2,"a","بالگرد چندمنظوره سبک"),
"Il-76MD CN":("جمهوری خلق چین",35000000,0,12,250,0,1,1,5,"a","ترابری نظامی"),
"Type 052":("جمهوری خلق چین",38000000,75,0,450,0,1,0,0,"s","ناوشکن چندمنظوره"),
"Type 054A":("جمهوری خلق چین",25000000,45,0,250,0,1,0,0,"s","ناو محافظ"),
"Type 093":("جمهوری خلق چین",45000000,65,0,50,0,1,0,0,"s","زیردریایی هسته‌ای"),
"Type 039":("جمهوری خلق چین",22000000,30,0,80,0,1,0,0,"s","زیردریایی دیزلی"),
"PL-12":("جمهوری خلق چین",3500000,2,0,0,0,10,0,0,"m","موشک هوا به هوا"),
"KD-88":("جمهوری خلق چین",5000000,3,0,0,0,10,0,0,"m","موشک کروز هوا به زمین"),
"KAB-500L CN":("جمهوری خلق چین",700000,1,0,0,0,10,0,0,"m","بمب لیزری"),
"KAB-1500L CN":("جمهوری خلق چین",1500000,2.5,0,0,0,10,0,0,"m","بمب لیزری سنگرشکن"),
"Kh-29T CN":("جمهوری خلق چین",4000000,2.5,0,0,0,10,0,0,"m","موشک تلویزیونی"),
"LAV III":("کانادا",2500000,1.5,0,15,0,5,0,0,"g","خودرو رزمی چرخ‌دار"),
"CF-18 Hornet":("کانادا",22000000,0,4,70,0,1,2,1,"a","جنگنده چندمنظوره"),
"Challenger 2":("بریتانیا",8500000,4,0,35,0,5,0,0,"g","تانک با زره چوبام"),
"Eurofighter":("بریتانیا",35000000,0,4.5,75,0,1,3,1,"a","جنگنده برتری هوایی دلتا"),
"AMX Leclerc":("فرانسه",9500000,3.5,0,30,0,5,0,0,"g","تانک شبکه‌محور"),
"Mirage 2000":("فرانسه",25000000,0,3.5,65,0,1,2,1,"a","جنگنده بال دلتا"),
"Leopard 2A5":("آلمان",8500000,4,0,32,0,5,0,0,"g","تانک اصلی میدان نبرد"),
"PzH 2000":("آلمان",7000000,3,0,25,0,1,0,0,"g","هویتزر خودکشش سریع"),
"C1 Ariete":("ایتالیا",7000000,3.5,0,30,0,5,0,0,"g","تانک اصلی میدان نبرد"),
"A129 Mangusta":("ایتالیا",10000000,0,1.5,40,0,1,2,2,"a","بالگرد تهاجمی ضدتانک"),
"Ula-class":("نروژ",20000000,30,0,70,0,1,0,0,"s","زیردریایی ساحلی کم‌صدا"),
"NASAMS":("نروژ",15000000,3,0,200,200,1,0,0,"d","پدافند شبکه‌محور"),
"JAS 39 Gripen":("سوئد",20000000,0,3,50,0,1,2,1,"a","جنگنده سبک جاده‌نشین"),
"Strf 90 CV90":("سوئد",3500000,2,0,20,0,5,0,0,"g","خودرو رزمی توپ 40"),
"Merkava Mk 3":("اسرائیل",6500000,4,0,35,0,5,0,0,"g","تانک با حفاظت خدمه"),
"Arrow 2":("اسرائیل",40000000,8,0,600,600,1,0,0,"d","سامانه ضد بالستیک"),
"Type 90 MBT":("ژاپن",9000000,4,0,35,0,5,0,0,"g","تانک خودکار ژاپنی"),
"Mitsubishi F-2":("ژاپن",30000000,0,4,80,0,1,3,1,"a","جنگنده ضدکشتی"),
"M-84A3":("یوگسلاوی",5500000,3,0,30,0,5,0,0,"g","تانک اصلی میدان نبرد"),
"2S7 Pion":("یوگسلاوی",6000000,4,0,35,0,1,0,0,"g","توپخانه سنگین 203"),
"M60A3":("NATO General",3500000,2.2,0,25,0,5,0,0,"g","تانک اقتصادی ناتو"),
"M113A3":("NATO General",1000000,0,1.2,10,0,5,0,0,"g","نفربر آلومینیومی"),
"F-5E":("NATO General",6000000,0,1.5,20,0,1,2,1,"a","جنگنده سبک صادراتی"),
"AH-1F Cobra":("NATO General",7000000,0,1.5,20,0,1,2,2,"a","بالگرد ضدزره"),
"T-72M1":("Moscow Pact General",3000000,1.8,0,22,0,5,0,0,"g","تانک صادراتی شوروی"),
"BTR-70":("Moscow Pact General",1200000,0.8,0,12,0,5,0,0,"g","نفربر چرخ‌دار سریع"),
"MiG-21bis":("Moscow Pact General",5000000,0,1.2,25,0,1,1,1,"a","رهگیر سبک ارزان"),
 "Mi-24D":("Moscow Pact General",6500000,2,0,35,0,1,2,2,"a","بالگرد تهاجمی زرهی"),
"Type 59D":("Shanghai Pact General",2000000,1.5,0,18,0,5,0,0,"g","تانک اقتصادی چینی"),
"Type 63":("Shanghai Pact General",800000,0.6,0,8,0,5,0,0,"g","نفربر دوزیست ارزان"),
"F-7MG":("Shanghai Pact General",4500000,0,1,22,0,1,2,1,"a","رهگیر تاکتیکی"),
 "Z-9G":("Shanghai Pact General",4000000,0,1,15,0,1,1,2,"a","بالگرد تهاجمی سبک")}

# Per-shot cost is derived from each missile/munition package. The original
# backup accidentally listed air-defense systems here, which made the missile
# strike UI unable to select any actual category-m unit.
SHOT_COST = {
    name: values[1] / max(values[6], 1)
    for name, values in UNITS.items()
    if values[9] == "m"
}
BTYPES = ["refinery","steel","aluminum","engineer","aviation","bank"]

async def _seed(db):
    for n,s,e,mr,ms,ma in COUNTRIES:
        tmin,tmax = (40000000,80000000) if (mr>=20 or ms>=20) else (20000000,60000000)
        parl_state = ""
        if n == "ایالات متحده آمریکا": parl_state = "deadlock:3"
        elif n == "ایران": parl_state = "approved"
        await db.execute("INSERT OR IGNORE INTO countries VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",(n,s,e,mr,ms,ma,tmin,tmax,1 if n in SIDE_LOCKED else 0,PARLIAMENT.get(n,""),SPECIAL.get(n,("",""))[0],""))
        await db.execute("""INSERT OR IGNORE INTO c_state
            (country,money,oil,steel,aluminum,tax_income,export_income,satisfaction,sanctioned,war,loan_rem,loan_per,parliament_state)
            VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            (n,350000000,150000,180,100,45000000,70000000,70,0,0,0,0,parl_state))
        await db.execute("INSERT OR IGNORE INTO c_meta (country, player_tg) VALUES (?,NULL)",(n,))
        for bt in BTYPES: await db.execute("INSERT OR IGNORE INTO c_build VALUES (?,?,0)",(n,bt))



async def init_db():
    Path(DB_PATH).parent.mkdir(parents=True, exist_ok=True)
    async with _db() as db:
        await db.execute("PRAGMA journal_mode=WAL")
        await db.execute("PRAGMA foreign_keys=ON")
        await db.execute("CREATE TABLE IF NOT EXISTS countries (name TEXT PRIMARY KEY, side TEXT, economy TEXT, max_refinery INT, max_steel INT, max_aluminum INT, tax_min REAL, tax_max REAL, side_locked INT, parliament TEXT, special TEXT, info TEXT DEFAULT '')")
        await db.execute("CREATE TABLE IF NOT EXISTS c_state (country TEXT PRIMARY KEY, money REAL, oil REAL, steel REAL, aluminum REAL, tax_income REAL, export_income REAL, satisfaction INT, sanctioned INT, war INT, loan_rem INT DEFAULT 0, loan_per REAL DEFAULT 0, parliament_state TEXT DEFAULT '')")
        await db.execute("CREATE TABLE IF NOT EXISTS c_build (country TEXT, btype TEXT, level INT DEFAULT 0, PRIMARY KEY(country,btype))")
        await db.execute("CREATE TABLE IF NOT EXISTS c_units (country TEXT, unit TEXT, qty INT DEFAULT 0, PRIMARY KEY(country,unit))")
        await db.execute("CREATE TABLE IF NOT EXISTS c_pilots (country TEXT, lvl INT, qty INT DEFAULT 0, PRIMARY KEY(country,lvl))")
        await db.execute("CREATE TABLE IF NOT EXISTS c_personnel (country TEXT, cat TEXT, cnt INT DEFAULT 0, PRIMARY KEY(country,cat))")
        await db.execute("CREATE TABLE IF NOT EXISTS c_meta (country TEXT PRIMARY KEY, president TEXT DEFAULT '', player_tg INT, username TEXT DEFAULT '')")
        await db.execute("CREATE TABLE IF NOT EXISTS users (tg_id INT PRIMARY KEY, is_admin INT DEFAULT 0, country TEXT, username TEXT DEFAULT '', full_name TEXT DEFAULT '', welcomed INT DEFAULT 0, blocked INT DEFAULT 0, language TEXT DEFAULT 'fa' CHECK(language IN ('fa','en')))")
        await db.execute("CREATE TABLE IF NOT EXISTS access_codes (code TEXT PRIMARY KEY, country TEXT, is_used INT DEFAULT 0)")
        await db.execute("CREATE TABLE IF NOT EXISTS tweet_blacklist (country TEXT PRIMARY KEY)")
        await db.execute("CREATE TABLE IF NOT EXISTS war_events (id INTEGER PRIMARY KEY AUTOINCREMENT, attacker TEXT, defender TEXT, etype TEXT, details TEXT, channel TEXT, forces TEXT DEFAULT '', created_at DATETIME DEFAULT CURRENT_TIMESTAMP)")
        await db.execute("CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value TEXT)")
        await db.execute("CREATE TABLE IF NOT EXISTS media_assets (key TEXT PRIMARY KEY, file_id TEXT)")
        await db.execute("CREATE TABLE IF NOT EXISTS custom_units (name TEXT PRIMARY KEY, country TEXT, money REAL, steel REAL, alu REAL, fuel REAL, weekly REAL, batch INT, pilot INT, crew INT, cat TEXT DEFAULT 'g', utype TEXT DEFAULT '', desc TEXT DEFAULT '', shot_cost REAL DEFAULT 0)")
        await db.execute("CREATE TABLE IF NOT EXISTS custom_builds (id INTEGER PRIMARY KEY AUTOINCREMENT, country TEXT, name TEXT, restype TEXT, per_level REAL, cost_money REAL, cost_steel REAL, max_level INT DEFAULT 5)")
        await db.execute("CREATE TABLE IF NOT EXISTS market (id INTEGER PRIMARY KEY AUTOINCREMENT, seller TEXT, unit TEXT, qty INT, price REAL, active INT DEFAULT 1)")
        await db.execute("CREATE TABLE IF NOT EXISTS trades (id INTEGER PRIMARY KEY AUTOINCREMENT, fc TEXT, tc TEXT, fg TEXT, fv REAL, tg TEXT, tv REAL, f_conf INT DEFAULT 0, t_conf INT DEFAULT 0, status TEXT DEFAULT 'pending')")
        await db.execute("CREATE TABLE IF NOT EXISTS scores (country TEXT, cat TEXT, pts INT DEFAULT 0, PRIMARY KEY(country,cat))")
        await db.execute("CREATE TABLE IF NOT EXISTS roles (id INTEGER PRIMARY KEY AUTOINCREMENT, country TEXT, kind TEXT, text TEXT, created_at DATETIME DEFAULT CURRENT_TIMESTAMP)")
        await db.execute("CREATE TABLE IF NOT EXISTS event_logs (id INTEGER PRIMARY KEY AUTOINCREMENT, etype TEXT, details TEXT, country TEXT, imp TEXT DEFAULT 'normal', created_at DATETIME DEFAULT CURRENT_TIMESTAMP)")
        await db.execute("CREATE TABLE IF NOT EXISTS score_entries (id INTEGER PRIMARY KEY AUTOINCREMENT, country TEXT, label TEXT, pts INT, created_at DATETIME DEFAULT CURRENT_TIMESTAMP)")
        await db.execute("CREATE TABLE IF NOT EXISTS undo_log (id INTEGER PRIMARY KEY AUTOINCREMENT, admin_tg INT, label TEXT, kind TEXT, args TEXT, created_at DATETIME DEFAULT CURRENT_TIMESTAMP)")
        await db.execute("CREATE TABLE IF NOT EXISTS modifs (country TEXT, target TEXT, pct REAL DEFAULT 0, PRIMARY KEY(country,target))")
        await db.execute("CREATE TABLE IF NOT EXISTS shop_country_items (country TEXT, unit TEXT, active INT NOT NULL DEFAULT 1 CHECK(active IN (0,1)), PRIMARY KEY(country,unit))")
        try: await db.execute("ALTER TABLE custom_units ADD COLUMN utype TEXT DEFAULT ''")
        except Exception: pass
        try: await db.execute("ALTER TABLE custom_units ADD COLUMN shot_cost REAL DEFAULT 0")
        except Exception: pass
        # Migration: اضافه کردن ستون‌های جدید به جداول موجود
        try: await db.execute("ALTER TABLE c_state ADD COLUMN parliament_state TEXT DEFAULT ''")
        except Exception: pass
        try: await db.execute("ALTER TABLE war_events ADD COLUMN forces TEXT DEFAULT ''")
        except Exception: pass
        try: await db.execute("ALTER TABLE users ADD COLUMN language TEXT DEFAULT 'fa'")
        except Exception: pass
        await db.execute("INSERT OR IGNORE INTO settings (key, value) VALUES ('oil_price', '80')")
        # Seed
        await _seed(db)
        # Update parliament_state برای کشورهای موجود
        for n,s,e,mr,ms,ma in COUNTRIES:
            parl_state = ""
            if n == "ایالات متحده آمریکا": parl_state = "deadlock:3"
            elif n == "ایران": parl_state = "approved"
            await db.execute("UPDATE c_state SET parliament_state=? WHERE country=? AND (parliament_state IS NULL OR parliament_state='')",(parl_state,n))
        for admin_id in INITIAL_ADMIN_IDS:
            await db.execute(
                "INSERT INTO users (tg_id,is_admin,language) VALUES (?,1,?) "
                "ON CONFLICT(tg_id) DO UPDATE SET is_admin=1",
                (admin_id, DEFAULT_LANGUAGE),
            )
        await db.commit()

@asynccontextmanager
async def _db(*, write: bool = False) -> AsyncIterator[aiosqlite.Connection]:
    c = await aiosqlite.connect(DB_PATH, timeout=30)
    try:
        await c.execute("PRAGMA foreign_keys=ON")
        await c.execute("PRAGMA busy_timeout=30000")
        await c.execute("PRAGMA synchronous=NORMAL")
        await c.execute("PRAGMA cache_size=-20000")
        await c.execute("PRAGMA temp_store=MEMORY")
        if write:
            await c.execute("BEGIN IMMEDIATE")
        yield c
    except Exception:
        if c.in_transaction:
            await c.rollback()
        raise
    finally:
        await c.close()

def _ud(i): return {"country":i[0],"money":i[1],"steel":i[2],"alu":i[3],"fuel":i[4],"weekly":i[5],"batch":i[6],"pilot":i[7],"crew":i[8],"cat":i[9],"desc":i[10]}
async def units_map(c):
    side = (await get_country(c))[1]
    gen = SIDE_GENERIC.get(side, "")
    # 1. یونیت‌های پیش‌فرض (Hardcoded)
    out = {}
    for name, values in UNITS.items():
        if values[0] in (c, gen):
            out[name] = _ud(values)
            out[name]["shot_cost"] = SHOT_COST.get(name, 0)

    # 2. یونیت‌های سفارشی (Database)
    async with _db() as db:
        cur = await db.execute(
            "SELECT cu.name,cu.country,cu.money,cu.steel,cu.alu,cu.fuel,cu.weekly,"
            "cu.batch,cu.pilot,cu.crew,cu.cat,cu.utype,cu.desc,cu.shot_cost "
            "FROM custom_units cu JOIN shop_country_items sci ON sci.unit=cu.name "
            "WHERE sci.country=? AND sci.active=1 AND (cu.country=? OR cu.country=?)",
            (c,c,gen),
        )
        for r in await cur.fetchall():
            # اگر کشور یونیت با کشور بازیکن برابر است OR با ساید جنریک برابر است
            if r[1] == c or r[1] == gen:
                out[r[0]] = {
                    "country": r[1], "money": r[2], "steel": r[3], "alu": r[4],
                    "fuel": r[5], "weekly": r[6], "batch": r[7], "pilot": r[8],
                    "crew": r[9], "cat": r[10], "utype": r[11], "desc": r[12],
                    "shot_cost": r[13] or 0,
                }
    return out
async def unit_type(c,n):
    if n in UNIT_TYPE: return UNIT_TYPE[n]
    async with _db() as db:
        cur = await db.execute("SELECT cat,utype FROM custom_units WHERE name=?",(n,)); r = await cur.fetchone()
        if r: return r[1] or DEFAULT_TYPE.get(r[0],"واحد")
    return DEFAULT_TYPE.get("g","واحد")
async def get_country(c):
    async with _db() as db:
        cur = await db.execute("SELECT name,side,economy,max_refinery,max_steel,max_aluminum,tax_min,tax_max,side_locked,parliament,special,info FROM countries WHERE name=?",(c,)); return await cur.fetchone()
async def all_countries():
    async with _db() as db:
        cur = await db.execute("SELECT name FROM countries"); return [r[0] for r in await cur.fetchall()]
async def get_state(c):
    async with _db() as db:
        cur = await db.execute("SELECT money,oil,steel,aluminum,tax_income,export_income,satisfaction,sanctioned,war,loan_rem,loan_per,parliament_state FROM c_state WHERE country=?",(c,)); return await cur.fetchone()
async def set_res(c,f,v,relative=False):
    """تغییر منابع: اگر relative=True، مقدار را اضافه/کم می‌کند؛ اگر False، جایگزین می‌کند"""
    if f not in EDITABLE_RESOURCE_FIELDS: return False
    async with _db(write=True) as db:
        if relative:
            cur = await db.execute(f"SELECT {f} FROM c_state WHERE country=?",(c,))
            r = await cur.fetchone()
            current = r[0] if r else 0
            new_val = current + v
            await db.execute(f"UPDATE c_state SET {f}=? WHERE country=?",(new_val,c))
        else:
            await db.execute(f"UPDATE c_state SET {f}=? WHERE country=?",(v,c))
        await db.commit()
        return True
async def toggle_flag(c,f):
    col = "sanctioned" if f=="sanctioned" else ("war" if f=="war" else None)
    if not col: return None
    async with _db() as db:
        cur = await db.execute(f"SELECT {col} FROM c_state WHERE country=?",(c,)); r = await cur.fetchone()
        nv = 0 if r[0] else 1
        await db.execute(f"UPDATE c_state SET {col}=? WHERE country=?",(nv,c)); await db.commit(); return nv
async def get_builds(c):
    async with _db() as db:
        cur = await db.execute("SELECT btype,level FROM c_build WHERE country=?",(c,)); return {r[0]:r[1] for r in await cur.fetchall()}
async def get_custom_builds(c):
    async with _db() as db:
        cur = await db.execute("SELECT id,name,restype,per_level,cost_money,cost_steel,max_level FROM custom_builds WHERE country=?",(c,)); return await cur.fetchall()
async def add_custom_build(c,name,restype,per_level,cost_money,cost_steel,max_level):
    if not await get_country(c):
        raise ValueError("unknown country")
    if not name or len(name) > 100 or restype not in RESOURCE_FIELDS:
        raise ValueError("invalid custom building name or resource")
    if not isinstance(max_level, int) or not 1 <= max_level <= 100:
        raise ValueError("custom building max level must be 1..100")
    if any(not math.isfinite(float(value)) or float(value) < 0 for value in (per_level, cost_money, cost_steel)):
        raise ValueError("custom building values must be finite and nonnegative")
    async with _db(write=True) as db:
        await db.execute("INSERT INTO custom_builds (country,name,restype,per_level,cost_money,cost_steel,max_level) VALUES (?,?,?,?,?,?,?)",(c,name,restype,per_level,cost_money,cost_steel,max_level))
        cur = await db.execute("SELECT last_insert_rowid()"); bid = (await cur.fetchone())[0]
        await db.execute("INSERT OR IGNORE INTO c_build VALUES (?,?,0)",(c,f"cb{bid}"))
        await db.commit(); return bid
async def upgrade(c,bt):
    async with _db(write=True) as db:
        cur = await db.execute("SELECT level FROM c_build WHERE country=? AND btype=?",(c,bt)); r = await cur.fetchone()
        if not r: return False,"ساختمان یافت نشد"
        lv = r[0]; co = await get_country(c); ca = 0

        if bt.startswith("cb"):
            bid = int(bt[2:])
            cur2 = await db.execute("SELECT name,cost_money,cost_steel,max_level FROM custom_builds WHERE id=?",(bid,)); cb = await cur2.fetchone()
            if not cb: return False,"تولیدی یافت نشد"
            cm, cs, mx = cb[1], cb[2], cb[3]
            ca = 0
            if lv >= mx: return False,f"سقف لول {mx}"
            # بررسی منابع
            cur4 = await db.execute("SELECT money,steel,aluminum FROM c_state WHERE country=?",(c,)); m,s,a = await cur4.fetchone()
            if m<cm or s<cs or a<ca: return False,f"منابع کافی نیست. نیاز: {cm:,.0f} دلار، {cs} فولاد، {ca} آلومینیوم"
            await db.execute("UPDATE c_state SET money=money-?,steel=steel-?,aluminum=aluminum-? WHERE country=?",(cm,cs,ca,c))
            await db.execute("UPDATE c_build SET level=? WHERE country=? AND btype=?",(lv+1,c,bt)); await db.commit()
            return True,f"ارتقا به لول {lv+1} انجام شد. هزینه کسر گردید."

        elif bt in ("engineer","aviation","bank"):
            mx = 5
            if lv >= mx: return False,f"سقف لول {mx}"
            cm, cs, ca = BUILDINGS[bt]["levels"][lv+1][0], BUILDINGS[bt]["levels"][lv+1][1], BUILDINGS[bt]["levels"][lv+1][2]
            cur4 = await db.execute("SELECT money,steel,aluminum FROM c_state WHERE country=?",(c,)); m,s,a = await cur4.fetchone()
            if m<cm or s<cs or a<ca: return False,f"منابع کافی نیست. نیاز: {cm:,.0f} دلار، {cs} فولاد، {ca} آلومینیوم"
            await db.execute("UPDATE c_state SET money=money-?,steel=steel-?,aluminum=aluminum-? WHERE country=?",(cm,cs,ca,c))
            await db.execute("UPDATE c_build SET level=? WHERE country=? AND btype=?",(lv+1,c,bt)); await db.commit()
            return True,f"ارتقا به لول {lv+1} انجام شد. هزینه کسر گردید."

        else:
            mx = {"refinery":co[3],"steel":co[4],"aluminum":co[5]}[bt]
            if lv >= mx: return False,f"سقف لول {mx}"
            b = BUILDINGS[bt]; cm, cs = b["cost_money"], b["cost_steel"]
            if bt in ("steel","aluminum"):
                cur3 = await db.execute("SELECT level FROM c_build WHERE country=? AND btype='refinery'",(c,))
                if (await cur3.fetchone())[0]*10000 < b["energy"]*(lv+1): return False,"نفت کافی برای انرژی نیست. بدون نفت، تولید متوقف است."
            cur4 = await db.execute("SELECT money,steel,aluminum FROM c_state WHERE country=?",(c,)); m,s,a = await cur4.fetchone()
            if m<cm or s<cs or a<ca: return False,f"منابع کافی نیست. نیاز: {cm:,.0f} دلار، {cs} فولاد، {ca} آلومینیوم"
            await db.execute("UPDATE c_state SET money=money-?,steel=steel-?,aluminum=aluminum-? WHERE country=?",(cm,cs,ca,c))
            await db.execute("UPDATE c_build SET level=? WHERE country=? AND btype=?",(lv+1,c,bt)); await db.commit()
            return True,f"ارتقا به لول {lv+1} انجام شد. هزینه کسر گردید."

async def get_pilots(c):
    async with _db() as db:
        cur = await db.execute("SELECT lvl,qty FROM c_pilots WHERE country=?",(c,)); return {r[0]:r[1] for r in await cur.fetchall()}
async def get_personnel(c):
    async with _db() as db:
        cur = await db.execute("SELECT cat,cnt FROM c_personnel WHERE country=?",(c,)); return {r[0]:r[1] for r in await cur.fetchall()}
async def set_personnel(c,cat,v):
    if cat not in PERSONNEL_CATS: raise ValueError("invalid personnel category")
    async with _db(write=True) as db:
        await db.execute("INSERT OR REPLACE INTO c_personnel VALUES (?,?,?)",(c,cat,max(0,int(v)))); await db.commit()
async def get_meta(c):
    async with _db() as db:
        cur = await db.execute("SELECT president,player_tg,username FROM c_meta WHERE country=?",(c,)); r = await cur.fetchone()
        return r if r else ("",None,"")
async def set_president(c,t):
    async with _db() as db:
        await db.execute("UPDATE c_meta SET president=? WHERE country=?",(t,c)); await db.commit()
async def build_unit(c,name):
    u = (await units_map(c)).get(name)
    if not u: return False,"یونیت یافت نشد"
    co = await get_country(c); bb = await get_builds(c)
    disc = 1.0
    if co[9].startswith("شورای عالی") and u["batch"]>=5: disc *= 0.9
    if bb.get("bank",0)>=5: disc *= 0.9
    cm, cs, ca = u["money"]*disc, u["steel"], u["alu"]
    async with _db(write=True) as db:
        cur = await db.execute("SELECT money,steel,aluminum FROM c_state WHERE country=?",(c,)); m,s,a = await cur.fetchone()
        if m<cm or s<cs or a<ca: return False,f"منابع کافی نیست. نیاز: {cm:,.0f} دلار، {cs} فولاد، {ca} آلومینیوم"
        await db.execute("UPDATE c_state SET money=money-?,steel=steel-?,aluminum=aluminum-? WHERE country=?",(cm,cs,ca,c))
        await db.execute("INSERT INTO c_units VALUES (?,?,?) ON CONFLICT(country,unit) DO UPDATE SET qty=qty+?",(c,name,u["batch"],u["batch"])); await db.commit()
    kind = "یک گردان" if u["batch"]==5 else ("یک بسته" if u["batch"]==10 else "یک واحد")
    return True,f"{kind} {name} ساخته شد و هزینه کامل کسر گردید."
async def fire_missiles(c,unit,cnt,target=None,point=None,language="fa"):
    def message(fa, en):
        return en if language == "en" else fa

    if not isinstance(cnt, int) or cnt <= 0:
        return False,message("تعداد موشک باید عدد صحیح مثبت باشد", "Munition count must be a positive integer.")
    unit_data = (await units_map(c)).get(unit)
    if not unit_data or unit_data.get("cat") != "m":
        return False,message("موشک یافت نشد", "Munition not found.")
    shot_cost = unit_data.get("shot_cost", 0)
    if shot_cost <= 0:
        return False,message("هزینه شلیک برای این مهمات تنظیم نشده است", "No shot cost is configured for this munition.")
    cost = shot_cost*cnt
    async with _db(write=True) as db:
        cur = await db.execute("SELECT qty FROM c_units WHERE country=? AND unit=?",(c,unit)); r = await cur.fetchone()
        if not r or r[0]<cnt: return False,message("موجودی موشک کافی نیست", "Insufficient munitions.")
        cur2 = await db.execute("SELECT money FROM c_state WHERE country=?",(c,))
        if (await cur2.fetchone())[0] < cost: return False,message(f"هزینه شلیک کافی نیست. نیاز: {cost:,.0f} دلار", f"Insufficient funds. Required: ${cost:,.0f}.")
        await db.execute("UPDATE c_state SET money=money-? WHERE country=?",(cost,c))
        await db.execute("UPDATE c_units SET qty=qty-? WHERE country=? AND unit=?",(cnt,c,unit))
        if target is not None and point is not None:
            await db.execute(
                "INSERT INTO war_events (attacker,defender,etype,details,channel) VALUES (?,?,?,?,?)",
                (c, target, "missile", f"{unit} x{cnt} @{point}", "main"),
            )
            await db.execute(
                "INSERT INTO event_logs (etype,details,country,imp) VALUES (?,?,?,?)",
                ("missile", f"{c} به {point} ({target}) [{cnt}x {unit}]", c, "high"),
            )
        await db.commit()
    return True,message(f"{cnt} موشک {unit} شلیک شد. هزینه شلیک: {cost:,.0f} دلار", f"Fired {cnt} {unit} munition(s). Shot cost: ${cost:,.0f}.")
async def get_oil_price():
    async with _db() as db:
        cur = await db.execute("SELECT value FROM settings WHERE key='oil_price'"); r = await cur.fetchone()
        return float(r[0]) if r else 80.0
async def set_oil_price(price):
    if not math.isfinite(float(price)) or float(price) < 0:
        raise ValueError("oil price must be a finite nonnegative number")
    async with _db() as db:
        await db.execute("INSERT OR REPLACE INTO settings (key, value) VALUES ('oil_price', ?)",(str(price),)); await db.commit()
async def _apply_yield_tx(conn: aiosqlite.Connection, c: str):
    state_cur = await conn.execute(
        "SELECT money,oil,steel,aluminum,tax_income,export_income,satisfaction,"
        "sanctioned,war,loan_rem,loan_per,parliament_state FROM c_state WHERE country=?",
        (c,),
    )
    st = await state_cur.fetchone()
    country_cur = await conn.execute(
        "SELECT name,side,economy,max_refinery,max_steel,max_aluminum,tax_min,tax_max,"
        "side_locked,parliament,special,info FROM countries WHERE name=?",
        (c,),
    )
    co = await country_cur.fetchone()
    if not st or not co:
        raise ValueError(f"unknown country: {c}")
    builds_cur = await conn.execute("SELECT btype,level FROM c_build WHERE country=?", (c,))
    b = {row[0]: row[1] for row in await builds_cur.fetchall()}
    mods_cur = await conn.execute("SELECT target,pct FROM modifs WHERE country=?", (c,))
    mods = {row[0]: row[1] for row in await mods_cur.fetchall()}

    def multiplier(key: str) -> float:
        return 1.0 + mods.get(key, 0) / 100.0

    money, oil, steel, aluminum = st[0], st[1], st[2], st[3]
    export_income, satisfaction = st[5], st[6]
    sanctioned, war, loan_remaining, loan_payment = st[7], st[8], st[9], st[10]
    parliament_state = st[11] or ""

    tax = random.uniform(co[6], co[7])
    tax *= 1.10 if b.get("bank", 0) >= 1 else 1.0
    tax *= multiplier("tax_income")
    exports = export_income
    if sanctioned:
        exports = export_income * 0.20 if b.get("bank", 0) >= 3 else 0
    if war:
        exports *= 0.75
    if (co[9] or "").startswith("کنگره خلق"):
        exports *= 1.10

    special = SPECIAL.get(c, (None, 0))
    extra = special[1] if special[0] and not sanctioned else 0
    repayment = loan_payment if loan_remaining > 0 else 0
    new_loan_remaining = max(loan_remaining - 1, 0)

    aviation_level = b.get("aviation", 0)
    if aviation_level > 0:
        capacity, pilot_level = BUILDINGS["aviation"]["levels"][aviation_level][3:5]
        capacity = int(capacity * multiplier("train_aviation"))
        await conn.execute(
            "INSERT INTO c_pilots VALUES (?,?,?) "
            "ON CONFLICT(country,lvl) DO UPDATE SET qty=qty+excluded.qty",
            (c, pilot_level, capacity),
        )

    oil_after = oil + int(b.get("refinery", 0) * 10000 * multiplier("prod_refinery"))
    steel_after, aluminum_after = steel, aluminum
    energy = b.get("steel", 0) * 1500 + b.get("aluminum", 0) * 2500
    if oil_after >= energy:
        steel_after += int(b.get("steel", 0) * 10 * multiplier("prod_steel"))
        aluminum_after += int(b.get("aluminum", 0) * 10 * multiplier("prod_aluminum"))
        oil_after -= energy

    interest = 0.0
    if b.get("bank", 0) >= 4 and not war:
        interest = money * 0.05 * multiplier("bank")

    custom_money = custom_oil = custom_steel = custom_aluminum = 0.0
    custom_cur = await conn.execute(
        "SELECT id,restype,per_level FROM custom_builds WHERE country=?", (c,)
    )
    for build_id, resource, per_level in await custom_cur.fetchall():
        level = b.get(f"cb{build_id}", 0)
        value = per_level * level
        if resource == "money": custom_money += value
        elif resource == "oil": custom_oil += value
        elif resource == "steel": custom_steel += value
        elif resource == "aluminum": custom_aluminum += value

    opec_bonus = 0.0
    if c in OPEC_MEMBERS:
        price_cur = await conn.execute("SELECT value FROM settings WHERE key='oil_price'")
        price_row = await price_cur.fetchone()
        oil_price = float(price_row[0]) if price_row else 80.0
        opec_bonus = oil_price * b.get("refinery", 0) * 10000

    new_parliament_state = parliament_state
    if parliament_state.startswith("deadlock:"):
        try:
            counter = int(parliament_state.split(":", 1)[1])
            if counter <= 1:
                exports *= 0.5
                new_parliament_state = "deadlock:3"
            else:
                new_parliament_state = f"deadlock:{counter - 1}"
        except ValueError:
            new_parliament_state = ""
    elif parliament_state.startswith("plan:") or parliament_state == "plan":
        exports *= 1.2
    elif parliament_state.startswith("cooldown:"):
        try:
            counter = int(parliament_state.split(":", 1)[1])
            new_parliament_state = f"cooldown:{counter - 1}" if counter > 1 else ""
        except ValueError:
            new_parliament_state = ""
    if war and c == "اسرائیل" and not parliament_state.startswith("cooldown:"):
        new_parliament_state = "cooldown:2"

    exports *= multiplier("export_income")
    money_growth = money * mods.get("money", 0) / 100.0
    oil_growth = (oil_after + custom_oil) * mods.get("oil", 0) / 100.0
    steel_growth = (steel_after + custom_steel) * mods.get("steel", 0) / 100.0
    aluminum_growth = (aluminum_after + custom_aluminum) * mods.get("aluminum", 0) / 100.0

    new_satisfaction = satisfaction
    if mods.get("satisfaction", 0):
        new_satisfaction = max(
            0,
            min(100, satisfaction + int(round(satisfaction * mods["satisfaction"] / 100.0))),
        )

    personnel_cur = await conn.execute("SELECT cat,cnt FROM c_personnel WHERE country=?", (c,))
    personnel = {row[0]: row[1] for row in await personnel_cur.fetchall()}
    for index, category in enumerate(PERSONNEL_CATS):
        percentage = mods.get(f"pers_{index}", 0)
        if percentage:
            current = personnel.get(category, 0)
            new_value = max(0, current + int(round(current * percentage / 100.0)))
            await conn.execute(
                "INSERT OR REPLACE INTO c_personnel VALUES (?,?,?)", (c, category, new_value)
            )

    pilots_cur = await conn.execute("SELECT lvl,qty FROM c_pilots WHERE country=?", (c,))
    pilots = {row[0]: row[1] for row in await pilots_cur.fetchall()}
    for level in range(1, 6):
        percentage = mods.get(f"pil_{level}", 0)
        if percentage:
            current = pilots.get(level, 0)
            new_value = max(0, current + int(round(current * percentage / 100.0)))
            await conn.execute(
                "INSERT OR REPLACE INTO c_pilots VALUES (?,?,?)", (c, level, new_value)
            )

    new_money = money + tax + exports + extra - repayment + interest + custom_money + opec_bonus + money_growth
    new_oil = oil_after + custom_oil + oil_growth
    new_steel = steel_after + custom_steel + steel_growth
    new_aluminum = aluminum_after + custom_aluminum + aluminum_growth
    await conn.execute(
        "UPDATE c_state SET money=?,oil=?,steel=?,aluminum=?,satisfaction=?,loan_rem=?,parliament_state=? WHERE country=?",
        (new_money,new_oil,new_steel,new_aluminum,new_satisfaction,new_loan_remaining,new_parliament_state,c),
    )
    return (new_money-money, new_oil-oil, new_steel-steel, new_aluminum-aluminum)


async def apply_yield(c):
    async with _db(write=True) as conn:
        result = await _apply_yield_tx(conn, c)
        await conn.commit()
        return result


async def apply_yield_all():
    """Apply one all-or-nothing turn to every seeded country."""

    async with _db(write=True) as conn:
        cur = await conn.execute("SELECT name FROM countries ORDER BY rowid")
        countries = [row[0] for row in await cur.fetchall()]
        out = []
        for country in countries:
            delta = await _apply_yield_tx(conn, country)
            out.append((country, *delta))
        await conn.commit()
        return out


async def apply_yield_all_with_undo(admin_tg: int):
    """Commit a complete turn and its rollback record together."""
    async with _db(write=True) as conn:
        snapshot = await _snapshot_yield_state_tx(conn)
        out = []
        for country in snapshot:
            delta = await _apply_yield_tx(conn, country)
            out.append((country, *delta))
        cursor = await conn.execute(
            "INSERT INTO undo_log (admin_tg,label,kind,args) VALUES (?,?,?,?)",
            (admin_tg, f"اعطای بازدهی ({len(out)} کشور)", "yield_batch",
             json.dumps({"s": snapshot}, ensure_ascii=False, separators=(",", ":"))),
        )
        await conn.execute(
            "INSERT INTO event_logs (etype,details,country,imp) VALUES (?,?,?,?)",
            ("yield", "بازدهی نوبت به همه کشورها اعطا شد", None, "normal"),
        )
        await conn.commit()
        return out, cursor.lastrowid


async def _snapshot_yield_state_tx(conn) -> dict[str, dict[str, Any]]:
    countries_cur = await conn.execute("SELECT name FROM countries ORDER BY rowid")
    snapshot: dict[str, dict[str, Any]] = {}
    for country, in await countries_cur.fetchall():
        state_cur = await conn.execute(
            "SELECT money,oil,steel,aluminum,tax_income,export_income,satisfaction,"
            "sanctioned,war,loan_rem,loan_per,parliament_state FROM c_state WHERE country=?",
            (country,),
        )
        pilots_cur = await conn.execute("SELECT lvl,qty FROM c_pilots WHERE country=?", (country,))
        personnel_cur = await conn.execute("SELECT cat,cnt FROM c_personnel WHERE country=?", (country,))
        snapshot[country] = {
            "state": list(await state_cur.fetchone()),
            "pilots": {str(row[0]): row[1] for row in await pilots_cur.fetchall()},
            "personnel": {row[0]: row[1] for row in await personnel_cur.fetchall()},
        }
    return snapshot


async def snapshot_yield_state() -> dict[str, dict[str, Any]]:
    """Capture every field that a yield turn can mutate."""

    async with _db() as conn:
        return await _snapshot_yield_state_tx(conn)


async def restore_yield_state(snapshot: dict[str, dict[str, Any]]) -> None:
    """Restore a yield snapshot atomically, including removed rows."""

    async with _db(write=True) as conn:
        for country, data in snapshot.items():
            if country not in {item[0] for item in COUNTRIES}:
                raise ValueError(f"unknown country in snapshot: {country}")
            state = data["state"]
            if len(state) != 12:
                raise ValueError("invalid yield snapshot")
            await conn.execute(
                "UPDATE c_state SET money=?,oil=?,steel=?,aluminum=?,tax_income=?,"
                "export_income=?,satisfaction=?,sanctioned=?,war=?,loan_rem=?,loan_per=?,"
                "parliament_state=? WHERE country=?",
                (*state, country),
            )
            await conn.execute("DELETE FROM c_pilots WHERE country=?", (country,))
            for level, quantity in data.get("pilots", {}).items():
                await conn.execute(
                    "INSERT INTO c_pilots VALUES (?,?,?)", (country, int(level), quantity)
                )
            await conn.execute("DELETE FROM c_personnel WHERE country=?", (country,))
            for category, count in data.get("personnel", {}).items():
                await conn.execute(
                    "INSERT INTO c_personnel VALUES (?,?,?)", (country, category, count)
                )
        await conn.commit()
async def upkeep(c):
    async with _db(write=True) as conn:
        country_cur = await conn.execute("SELECT side FROM countries WHERE name=?", (c,))
        row = await country_cur.fetchone()
        if not row:
            raise ValueError(f"unknown country: {c}")
        general = SIDE_GENERIC.get(row[0], "")
        weekly = {
            name: values[5]
            for name, values in UNITS.items()
            if values[0] in {c, general}
        }
        custom_cur = await conn.execute(
            "SELECT name,weekly FROM custom_units WHERE country=? OR country=?", (c, general)
        )
        weekly.update({name: cost for name, cost in await custom_cur.fetchall()})
        units_cur = await conn.execute("SELECT unit,qty FROM c_units WHERE country=?", (c,))
        total = sum(weekly.get(name, 0) * quantity for name, quantity in await units_cur.fetchall())
        if total:
            await conn.execute("UPDATE c_state SET oil=MAX(oil-?,0) WHERE country=?", (total,c))
        await conn.commit()
        return total
async def upkeep_all():
    async with _db(write=True) as conn:
        countries_cur = await conn.execute("SELECT name,side FROM countries")
        countries = await countries_cur.fetchall()
        custom_cur = await conn.execute(
            "SELECT name,country,weekly FROM custom_units"
        )
        custom_units = await custom_cur.fetchall()
        total = 0.0
        for country, side in countries:
            general = SIDE_GENERIC.get(side, "")
            weekly = {
                name: values[5]
                for name, values in UNITS.items()
                if values[0] in {country, general}
            }
            for name, owner, cost in custom_units:
                if owner in {country, general}:
                    weekly[name] = cost
            units_cur = await conn.execute(
                "SELECT unit,qty FROM c_units WHERE country=?", (country,)
            )
            country_total = sum(weekly.get(name, 0) * quantity for name, quantity in await units_cur.fetchall())
            if country_total:
                await conn.execute(
                    "UPDATE c_state SET oil=MAX(oil-?,0) WHERE country=?",
                    (country_total, country),
                )
            total += country_total
        await conn.commit()
        return total
async def take_loan(c):
    async with _db(write=True) as db:
        bank_cur = await db.execute(
            "SELECT level FROM c_build WHERE country=? AND btype='bank'", (c,)
        )
        bank_row = await bank_cur.fetchone()
        if not bank_row or bank_row[0] < 2: return False,"نیاز به بانک لول 2"
        loan_cur = await db.execute("SELECT loan_rem FROM c_state WHERE country=?", (c,))
        loan_row = await loan_cur.fetchone()
        if not loan_row: return False,"کشور یافت نشد"
        if loan_row[0] > 0: return False,"وام قبلی باز نشده"
        await db.execute("UPDATE c_state SET money=money+100000000, loan_rem=2, loan_per=50000000 WHERE country=?",(c,)); await db.commit()
    return True,"وام 100 میلیون دلار دریافت شد. بازپرداخت 50 میلیون در هر نوبت."
async def add_score(c,cat,p):
    async with _db() as db:
        await db.execute("INSERT OR IGNORE INTO scores VALUES (?,?,0)",(c,cat))
        await db.execute("UPDATE scores SET pts=pts+? WHERE country=? AND cat=?",(p,c,cat)); await db.commit()
async def get_scores():
    async with _db() as db:
        cur = await db.execute("SELECT country,SUM(pts) FROM scores GROUP BY country ORDER BY 2 DESC"); return await cur.fetchall()
async def score_of(c):
    async with _db() as db:
        cur = await db.execute("SELECT COALESCE(SUM(pts),0) FROM scores WHERE country=?",(c,)); return (await cur.fetchone())[0]
async def change_side(c,side):
    co = await get_country(c)
    if not co or side not in {*SIDE_GENERIC, "بی‌طرف"}:
        return False,"کشور یا ساید نامعتبر است"
    if co[8]: return False,f"{c} قفل ایدئولوژیک دارد و نمی‌تواند ساید عوض کند"
    async with _db() as db:
        await db.execute("UPDATE countries SET side=? WHERE name=?",(side,c)); await db.commit(); return True,"ساید تغییر کرد"
async def set_info(c,t):
    async with _db() as db:
        await db.execute("UPDATE countries SET info=? WHERE name=?",(t,c)); await db.commit()
async def set_cap(c,bt,v):
    if bt not in ("refinery","steel","aluminum") or not isinstance(v, int) or v < 0 or v > 100: return False
    async with _db() as db:
        await db.execute(f"UPDATE countries SET max_{bt}=? WHERE name=?",(v,c)); await db.commit(); return True
async def bl_add(c):
    async with _db() as db:
        await db.execute("INSERT OR IGNORE INTO tweet_blacklist VALUES (?)",(c,)); await db.commit()
async def bl_del(c):
    async with _db() as db:
        await db.execute("DELETE FROM tweet_blacklist WHERE country=?",(c,)); await db.commit()
async def bl_is(c):
    async with _db() as db:
        cur = await db.execute("SELECT 1 FROM tweet_blacklist WHERE country=?",(c,)); return await cur.fetchone() is not None
async def set_media(k,f):
    async with _db() as db:
        await db.execute("INSERT OR REPLACE INTO media_assets VALUES (?,?)",(k,f)); await db.commit()
async def get_media(k):
    async with _db() as db:
        cur = await db.execute("SELECT file_id FROM media_assets WHERE key=?",(k,)); r = await cur.fetchone(); return r[0] if r else None
async def get_setting(k,d="1"):
    async with _db() as db:
        cur = await db.execute("SELECT value FROM settings WHERE key=?",(k,)); r = await cur.fetchone(); return r[0] if r else d
async def set_setting(k,v):
    async with _db() as db:
        await db.execute("INSERT OR REPLACE INTO settings VALUES (?,?)",(k,v)); await db.commit()
async def is_admin(tg):
    async with _db() as db:
        cur = await db.execute("SELECT is_admin FROM users WHERE tg_id=?",(tg,)); r = await cur.fetchone(); return bool(r and r[0])
async def add_admin(tg):
    async with _db(write=True) as db:
        await db.execute("INSERT INTO users (tg_id,is_admin) VALUES (?,1) ON CONFLICT(tg_id) DO UPDATE SET is_admin=1",(tg,)); await db.commit()
async def admin_ids():
    async with _db() as db:
        cur = await db.execute("SELECT tg_id FROM users WHERE is_admin=1"); return [r[0] for r in await cur.fetchall()]
async def get_user(tg):
    async with _db() as db:
        cur = await db.execute("SELECT is_admin,country,username,full_name,welcomed,blocked FROM users WHERE tg_id=?",(tg,)); return await cur.fetchone()
async def capture(tg,un,fn):
    async with _db(write=True) as db:
        await db.execute(
            "INSERT INTO users (tg_id,username,full_name,language) VALUES (?,?,?,?) "
            "ON CONFLICT(tg_id) DO UPDATE SET username=excluded.username, full_name=excluded.full_name",
            (tg,un or "",fn or "",DEFAULT_LANGUAGE),
        ); await db.commit()
async def get_language(tg):
    async with _db() as db:
        cur = await db.execute("SELECT language FROM users WHERE tg_id=?", (tg,))
        row = await cur.fetchone()
        return row[0] if row and row[0] in {"fa", "en"} else DEFAULT_LANGUAGE
async def set_language(tg, language):
    if language not in {"fa", "en"}:
        raise ValueError("language must be fa or en")
    async with _db(write=True) as db:
        await db.execute(
            "INSERT INTO users (tg_id,language) VALUES (?,?) "
            "ON CONFLICT(tg_id) DO UPDATE SET language=excluded.language",
            (tg, language),
        )
        await db.commit()
async def welcomed(tg):
    u = await get_user(tg); return bool(u and u[4])
async def set_welcomed(tg):
    async with _db() as db:
        await db.execute("UPDATE users SET welcomed=1 WHERE tg_id=?",(tg,)); await db.commit()
async def gen_code(c):
    """Create one active registration code and detach the previous commander.

    Code invalidation, commander detachment, and insertion happen under one
    write lock, so two admins cannot accidentally leave multiple active codes.
    """

    if c not in await all_countries():
        raise ValueError("unknown country")
    async with _db(write=True) as db:
        cur = await db.execute("SELECT player_tg FROM c_meta WHERE country=?", (c,))
        row = await cur.fetchone()
        previous_tg = row[0] if row else None
        if previous_tg is not None:
            await db.execute("UPDATE users SET country=NULL WHERE tg_id=?", (previous_tg,))
        await db.execute(
            "UPDATE c_meta SET player_tg=NULL, username='' WHERE country=?", (c,)
        )
        await db.execute(
            "UPDATE access_codes SET is_used=1 WHERE country=? AND is_used=0", (c,)
        )
        for _ in range(20):
            code = "RD-" + "".join(secrets.choice(string.ascii_uppercase + string.digits) for _ in range(16))
            cur = await db.execute("SELECT 1 FROM access_codes WHERE code=?", (code,))
            if not await cur.fetchone():
                break
        else:
            raise RuntimeError("could not generate a unique registration code")
        await db.execute("INSERT INTO access_codes VALUES (?,?,0)", (code, c))
        await db.commit()
        return code
async def list_codes():
    async with _db() as db:
        cur = await db.execute("SELECT code,country FROM access_codes WHERE is_used=0"); return await cur.fetchall()
async def register(tg,code):
    async with _db(write=True) as db:
        cur_u = await db.execute(
            "SELECT country,username,full_name,welcomed,blocked FROM users WHERE tg_id=?", (tg,)
        )
        u = await cur_u.fetchone()
        if u and u[4]:
            return "BLOCKED"
        cur = await db.execute("SELECT country FROM access_codes WHERE code=? AND is_used=0",(code,))
        r = await cur.fetchone()
        if not r: return None
        c = r[0]
        changed = await db.execute(
            "UPDATE access_codes SET is_used=1 WHERE code=? AND is_used=0", (code,)
        )
        if changed.rowcount != 1:
            return None

        if u and u[0]:
            await db.execute(
                "UPDATE c_meta SET player_tg=NULL, username='' WHERE country=? AND player_tg=?",
                (u[0], tg),
            )
        occupant = await db.execute("SELECT player_tg FROM c_meta WHERE country=?", (c,))
        occupant_row = await occupant.fetchone()
        if occupant_row and occupant_row[0] is not None and occupant_row[0] != tg:
            await db.execute(
                "UPDATE users SET country=NULL WHERE tg_id=?", (occupant_row[0],)
            )

        un = u[1] if u else ""
        fn = u[2] if u else ""
        welcomed_value = u[3] if u else 0
        await db.execute("""INSERT INTO users (tg_id,country,username,full_name,welcomed,blocked)
                            VALUES (?,?,?,?,?,0)
                            ON CONFLICT(tg_id) DO UPDATE SET
                            country=excluded.country,
                            username=excluded.username,
                            full_name=excluded.full_name,
                            blocked=users.blocked""",
                         (tg,c,un or "",fn or "",welcomed_value))

        await db.execute("UPDATE c_meta SET player_tg=?, username=? WHERE country=?",(tg,un,c))
        await db.commit()
        return c

async def add_role(c,kind,text):
    async with _db() as db:
        await db.execute("INSERT INTO roles (country,kind,text) VALUES (?,?,?)",(c,kind,text)); await db.commit()
async def list_roles(c):
    async with _db() as db:
        cur = await db.execute("SELECT id,kind,text,created_at FROM roles WHERE country=? ORDER BY id DESC",(c,)); return await cur.fetchall()
async def del_role(i):
    async with _db() as db:
        await db.execute("DELETE FROM roles WHERE id=?",(i,)); await db.commit()
async def log_event(t,d,c=None,imp="normal"):
    async with _db(write=True) as db:
        await db.execute("INSERT INTO event_logs (etype,details,country,imp) VALUES (?,?,?,?)",(t,d,c,imp)); await db.commit()
    if imp=="high":
        LOGGER.info("high-priority game event type=%s country=%s details=%s", t, c, d)
async def get_logs(t=None,c=None,lim=30):
    async with _db() as db:
        q = "SELECT id,etype,details,country,imp,created_at FROM event_logs WHERE 1=1"
        args = []
        if t: q += " AND etype=?"; args.append(t)
        if c: q += " AND country=?"; args.append(c)
        q += " ORDER BY id DESC LIMIT ?"; args.append(lim)
        cur = await db.execute(q,args); return await cur.fetchall()
async def search_logs(k):
    async with _db() as db:
        cur = await db.execute("SELECT id,etype,details,country,imp,created_at FROM event_logs WHERE details LIKE ? ORDER BY id DESC LIMIT 20",(f"%{k}%",)); return await cur.fetchall()
async def del_log(i):
    async with _db() as db:
        await db.execute("DELETE FROM event_logs WHERE id=?",(i,)); await db.commit()
async def log_war(a,d,t,det,ch,forces=""):
    async with _db() as db:
        await db.execute("INSERT INTO war_events (attacker,defender,etype,details,channel,forces) VALUES (?,?,?,?,?,?)",(a,d,t,det,ch,forces)); await db.commit()
async def record_march(country, march_type, origin, destination, arrival, forces):
    async with _db(write=True) as connection:
        await connection.execute(
            "INSERT INTO war_events (attacker,defender,etype,details,channel,forces) VALUES (?,?,?,?,?,?)",
            (country, destination, f"march_{march_type}", f"{origin}->{destination}@{arrival}", "news", forces),
        )
        await connection.execute(
            "INSERT INTO event_logs (etype,details,country,imp) VALUES (?,?,?,?)",
            ("march", f"{country} ({march_type}) به {destination} ساعت {arrival}", country, "high"),
        )
        await connection.execute(
            "INSERT INTO event_logs (etype,details,country,imp) VALUES (?,?,?,?)",
            ("army", f"{country} | نیروهای اعزامی لشکرکشی به {destination}:\n{forces}", country, "normal"),
        )
        await connection.commit()
async def add_custom_unit(v):
    values = tuple(v)
    if len(values) == 13:
        values += (0,)
    if len(values) != 14:
        raise ValueError("custom unit requires 14 fields")
    name, scope, money, steel, aluminum, fuel, weekly, batch, pilot, crew, cat, utype, desc, shot_cost = values
    valid_scopes = set(await all_countries()) | set(SIDE_GENERIC.values())
    if (not isinstance(name, str) or not name or len(name.encode("utf-8")) > 45
            or "<" in name or ">" in name or name in UNITS
            or scope not in valid_scopes or cat not in CATS or not isinstance(batch, int)
            or batch <= 0 or not desc or (cat == "m" and shot_cost <= 0)):
        raise ValueError("invalid custom unit")
    if any(not math.isfinite(float(value)) or float(value) < 0 for value in (money, steel, aluminum, fuel, weekly, pilot, crew, shot_cost)):
        raise ValueError("custom unit values must be finite and nonnegative")
    async with _db(write=True) as db:
        await db.execute(
            "INSERT INTO custom_units "
            "(name,country,money,steel,alu,fuel,weekly,batch,pilot,crew,cat,utype,desc,shot_cost) "
            "VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            values,
        ); await db.commit()
async def del_custom_unit(n):
    async with _db(write=True) as db:
        await db.execute("DELETE FROM shop_country_items WHERE unit=?",(n,))
        await db.execute("DELETE FROM custom_units WHERE name=?",(n,)); await db.commit()
async def list_custom_units():
    async with _db() as db:
        cur = await db.execute("SELECT name,country,cat,money,steel,alu,batch,shot_cost,desc FROM custom_units ORDER BY name"); return await cur.fetchall()


async def shop_items_for_country(c):
    country = await get_country(c)
    if not country:
        return []
    generic = SIDE_GENERIC.get(country[1], "")
    async with _db() as connection:
        cursor = await connection.execute(
            "SELECT cu.name,cu.country,cu.cat,cu.money,cu.steel,cu.alu,cu.batch,cu.shot_cost,"
            "COALESCE(sci.active,0),cu.desc FROM custom_units cu "
            "LEFT JOIN shop_country_items sci ON sci.unit=cu.name AND sci.country=? "
            "WHERE cu.country=? OR cu.country=? ORDER BY cu.name",
            (c,c,generic),
        )
        return await cursor.fetchall()


async def set_shop_item_active(c, unit, active):
    country = await get_country(c)
    if not country:
        return False
    generic = SIDE_GENERIC.get(country[1], "")
    async with _db(write=True) as connection:
        cursor = await connection.execute(
            "SELECT 1 FROM custom_units WHERE name=? AND (country=? OR country=?)",
            (unit,c,generic),
        )
        if not await cursor.fetchone():
            return False
        await connection.execute(
            "INSERT INTO shop_country_items (country,unit,active) VALUES (?,?,?) "
            "ON CONFLICT(country,unit) DO UPDATE SET active=excluded.active",
            (c,unit,1 if active else 0),
        )
        await connection.commit()
        return True
async def add_listing(c,u,q,p):
    if not c or not u or not isinstance(q, int) or q <= 0 or not math.isfinite(float(p)) or p <= 0:
        return False
    async with _db(write=True) as db:
        cur = await db.execute("SELECT qty FROM c_units WHERE country=? AND unit=?",(c,u)); r = await cur.fetchone()
        if not r or r[0]<q: return False
        await db.execute("UPDATE c_units SET qty=qty-? WHERE country=? AND unit=?",(q,c,u))
        await db.execute("INSERT INTO market (seller,unit,qty,price) VALUES (?,?,?,?)",(c,u,q,p)); await db.commit(); return True
async def list_market():
    async with _db() as db:
        cur = await db.execute("SELECT id,seller,unit,qty,price FROM market WHERE active=1"); return await cur.fetchall()
async def buy(bc,lid):
    if not bc:
        return "کشور ثبت نشده است"
    async with _db(write=True) as db:
        cur = await db.execute("SELECT seller,unit,qty,price FROM market WHERE id=? AND active=1",(lid,)); r = await cur.fetchone()
        if not r: return "آگهی وجود ندارد"
        s,u,q,p = r
        if s==bc: return "نمی‌توانی از خودت بخری"
        cur2 = await db.execute("SELECT money FROM c_state WHERE country=?",(bc,))
        if (await cur2.fetchone())[0] < p: return "پول کافی نیست"
        await db.execute("UPDATE c_state SET money=money-? WHERE country=?",(p,bc))
        await db.execute("UPDATE c_state SET money=money+? WHERE country=?",(p,s))
        await db.execute("INSERT INTO c_units VALUES (?,?,?) ON CONFLICT(country,unit) DO UPDATE SET qty=qty+?",(bc,u,q,q))
        await db.execute("UPDATE market SET active=0 WHERE id=?",(lid,)); await db.commit(); return True
async def create_trade(fc,tc,fg,fv,tg_,tv):
    if not fc or not tc or fc == tc:
        raise ValueError("trade requires two different countries")
    if fg not in RESOURCE_FIELDS or tg_ not in RESOURCE_FIELDS:
        raise ValueError("invalid resource")
    if not all(math.isfinite(float(v)) and float(v) > 0 for v in (fv, tv)):
        raise ValueError("trade amounts must be positive")
    async with _db(write=True) as db:
        await db.execute("INSERT INTO trades (fc,tc,fg,fv,tg,tv) VALUES (?,?,?,?,?,?)",(fc,tc,fg,fv,tg_,tv)); await db.commit()
        cur = await db.execute("SELECT last_insert_rowid()"); return (await cur.fetchone())[0]
async def pending_trades(c):
    async with _db() as db:
        cur = await db.execute("SELECT id,fc,tc,fg,fv,tg,tv,f_conf,t_conf FROM trades WHERE (fc=? OR tc=?) AND status='pending'",(c,c)); return await cur.fetchall()
async def all_trades():
    async with _db() as db:
        cur = await db.execute("SELECT id,fc,tc,fg,fv,tg,tv,status FROM trades ORDER BY id DESC LIMIT 20"); return await cur.fetchall()
async def confirm_trade(cid,c):
    async with _db(write=True) as db:
        cur = await db.execute(
            "SELECT f_conf,t_conf,fc,tc,fg,fv,tg,tv,status FROM trades WHERE id=?",
            (cid,),
        )
        row = await cur.fetchone()
        if not row:
            return False,"ترید یافت نشد"
        fcf,tcf,fc,tc,fg,fv,tg_,tv,status = row
        if status != "pending":
            return False,"این ترید قبلاً بسته شده است"
        if fg not in RESOURCE_FIELDS or tg_ not in RESOURCE_FIELDS:
            return False,"منبع نامعتبر است"
        if c == fc:
            fcf = 1
        elif c == tc:
            tcf = 1
        else:
            return False,"طرف این ترید نیستی"

        if fcf and tcf:
            from_balance = await db.execute(
                f"SELECT {fg} FROM c_state WHERE country=?", (fc,)
            )
            to_balance = await db.execute(
                f"SELECT {tg_} FROM c_state WHERE country=?", (tc,)
            )
            from_row, to_row = await from_balance.fetchone(), await to_balance.fetchone()
            if not from_row or from_row[0] < fv:
                return False,"منابع کشور پیشنهاددهنده کافی نیست"
            if not to_row or to_row[0] < tv:
                return False,"منابع کشور طرف مقابل کافی نیست"

            await db.execute(f"UPDATE c_state SET {fg}={fg}-? WHERE country=?",(fv,fc))
            await db.execute(f"UPDATE c_state SET {tg_}={tg_}+? WHERE country=?",(tv,fc))
            await db.execute(f"UPDATE c_state SET {tg_}={tg_}-? WHERE country=?",(tv,tc))
            await db.execute(f"UPDATE c_state SET {fg}={fg}+? WHERE country=?",(fv,tc))
            await db.execute(
                "UPDATE trades SET f_conf=1,t_conf=1,status='done' WHERE id=? AND status='pending'",
                (cid,),
            )
            await db.commit(); return True,"ترید تکمیل و منابع جابه‌جا شد"

        await db.execute(
            "UPDATE trades SET f_conf=?,t_conf=? WHERE id=? AND status='pending'",
            (fcf,tcf,cid),
        )
        await db.commit(); return True,"تایید شد. منتظر تایید طرف مقابل"
async def cancel_trade(cid,c):
    async with _db(write=True) as db:
        cur = await db.execute("SELECT fc,tc,status FROM trades WHERE id=?",(cid,)); r = await cur.fetchone()
        if not r or c not in r[:2]: return False
        if r[2] != "pending": return False
        changed = await db.execute("UPDATE trades SET status='cancelled' WHERE id=? AND status='pending'",(cid,)); await db.commit(); return changed.rowcount == 1
async def reset_country(c):
    async with _db(write=True) as db:
        await db.execute("UPDATE c_state SET money=350000000,oil=150000,steel=180,aluminum=100,tax_income=45000000,export_income=70000000,satisfaction=70,sanctioned=0,war=0,loan_rem=0,loan_per=0 WHERE country=?",(c,))
        await db.execute("UPDATE c_build SET level=0 WHERE country=?",(c,))
        await db.execute("DELETE FROM c_units WHERE country=?",(c,))
        await db.execute("DELETE FROM c_pilots WHERE country=?",(c,))
        await db.execute("DELETE FROM c_personnel WHERE country=?",(c,))
        await db.execute("DELETE FROM roles WHERE country=?",(c,))
        await db.execute("DELETE FROM scores WHERE country=?",(c,))
        await db.execute("DELETE FROM score_entries WHERE country=?",(c,))
        await db.execute("DELETE FROM modifs WHERE country=?",(c,))
        await db.execute("UPDATE market SET active=0 WHERE seller=? AND active=1", (c,))
        await db.execute("UPDATE trades SET status='cancelled' WHERE status='pending' AND (fc=? OR tc=?)", (c, c))
        await db.commit()
async def wipe_all():
    async with _db(write=True) as db:
        for t in ["c_state","c_build","c_units","c_pilots","c_personnel","c_meta","access_codes","roles","event_logs","war_events","market","trades","scores","score_entries","undo_log","modifs","tweet_blacklist","media_assets","shop_country_items","custom_units","custom_builds"]:
            await db.execute(f"DELETE FROM {t}")
        await db.execute("DELETE FROM users WHERE is_admin=0")
        await db.execute("UPDATE users SET country=NULL, blocked=0, welcomed=0 WHERE is_admin=1")
        await db.execute("INSERT OR REPLACE INTO settings (key,value) VALUES ('bot_active','1'),('oil_price','80')")
        await _seed(db)
        await db.commit()

def _fmt_unit(q,n,cat):
    t = UNIT_TYPE.get(n)
    if not t:
        t = DEFAULT_TYPE.get(cat,"واحد")
    if cat=="g": return f"{q} {t} {n}"
    if cat=="d": return f"{q} سامانه {t} {n}" if t!="رادار" else f"{q} {t} {n}"
    if cat=="a": return f"{q} فروند {t} {n}"
    if cat=="s": return f"{q} واحد {t} {n}"
    return f"{q} عدد {t} {n}"


def _fmt_unit_en(quantity, name, category):
    labels = {"g":"unit", "d":"system", "a":"aircraft", "s":"vessel", "m":"munition"}
    return f"{quantity:,} × {name} ({labels.get(category, 'unit')})"



async def adjust_personnel(c, cat, delta):
    async with _db(write=True) as db:
        cur = await db.execute("SELECT cnt FROM c_personnel WHERE country=? AND cat=?",(c,cat))
        r = await cur.fetchone()
        current = r[0] if r else 0
        new_val = max(0, current + delta)
        await db.execute("INSERT OR REPLACE INTO c_personnel VALUES (?,?,?)",(c,cat,new_val))
        await db.commit(); return new_val

async def adjust_pilots(c, lv, delta):
    async with _db(write=True) as db:
        cur = await db.execute("SELECT qty FROM c_pilots WHERE country=? AND lvl=?",(c,lv))
        r = await cur.fetchone()
        current = r[0] if r else 0
        new_val = max(0, current + delta)
        await db.execute("INSERT OR REPLACE INTO c_pilots VALUES (?,?,?)",(c,lv,new_val))
        await db.commit(); return new_val

async def sheet(c, language="fa"):
    st = await get_state(c); co = await get_country(c); b = await get_builds(c)
    pil = await get_pilots(c); per = await get_personnel(c); pr,ptg,un = await get_meta(c)
    sc = await score_of(c)
    async with _db() as db:
        cur = await db.execute("SELECT unit,qty FROM c_units WHERE country=? AND qty>0",(c,)); units = await cur.fetchall()
        cur2 = await db.execute("SELECT name,cat FROM custom_units"); ccat = {r[0]:r[1] for r in await cur2.fetchall()}
    if language == "en":
        economy = {"لیبرالیستی":"Liberal", "مختلط":"Mixed", "سوسیالیستی":"Socialist"}.get(co[2], co[2])
        lines = [
            f"[🏳️] Country: {country_label(c, language)}",
            f"[👨‍💼] President: {pr or '—'}",
            f"[📈] Economy: {economy}",
            f"[🚫] Sanctions: {'Active' if st[7] else 'None'}",
            f"[😃] Public satisfaction: {st[6]}%",
            f"[‼️] Score: {sc}",
            "Info:", co[11] or "—", "", "# Economy", "",
            f"[💰] Treasury: ${st[0]:,.0f}",
            f"[🛢] Oil: {st[1]:,.0f} barrels",
            f"[🪨] Steel: {st[2]:,.0f} tonnes",
            f"[⚙️] Aluminum: {st[3]:,.0f} tonnes",
            f"[📊] Tax income: ${st[4]:,.0f}",
            f"[💸] Export income: ${st[5]:,.0f}",
            "", "🏢 Buildings", "",
        ]
        building_names = {"bank":"Central Bank", "refinery":"Oil Refinery", "steel":"Steel Complex", "aluminum":"Aluminum Works", "engineer":"Engineering School", "aviation":"Aviation Academy"}
        for key in ("bank", "refinery", "steel", "aluminum", "engineer", "aviation"):
            level = b.get(key, 0)
            if level <= 0:
                continue
            if key == "bank": detail = BANK_BENEFITS_EN.get(level, "—")
            elif key == "refinery": detail = f"{level * 10000:,} barrels per turn"
            elif key == "steel": detail = f"{level * 10:,} tonnes per turn"
            elif key == "aluminum": detail = f"{level * 10:,} tonnes per turn"
            elif key == "engineer": detail = f"{level * 50:,} engineers"
            else:
                capacity, pilot_level = BUILDINGS["aviation"]["levels"][level][3:5]
                detail = f"trains {capacity} level-{pilot_level} pilots per turn"
            lines += [f"{building_names[key]} — level {level}", f"Benefit: {detail}", ""]
        for build_id,name,resource,per_level,_cm,_cs,_maximum in await get_custom_builds(c):
            level = b.get(f"cb{build_id}",0)
            if level > 0: lines += [f"{name} — level {level}", f"Yield: {per_level * level:,.0f} {resource} per turn", ""]
        lines += ["⚜️ Barracks", ""]
        for category in PERSONNEL_CATS: lines.append(f"{PERSONNEL_EN[category]}: {per.get(category,0):,}")
        for level in range(1,6): lines.append(f"Level-{level} pilots: {pil.get(level,0):,}")
        lines.append("")
        groups = {"g":[],"d":[],"a":[],"s":[],"m":[]}
        for name,quantity in units:
            category = ccat.get(name, UNITS.get(name,(None,None,None,None,None,None,None,None,None,"g",""))[9])
            groups.setdefault(category,[]).append((name,quantity))
        for category in ("g","d","a","s","m"):
            if groups.get(category):
                lines += [CAT_HEADERS_EN[category], ""]
                lines += [_fmt_unit_en(quantity,name,category) for name,quantity in groups[category]]
                lines.append("")
        entries = await list_score_entries(c)
        if entries:
            lines += ["🏅 Score entries", ""]
            lines += [f"{label} = {points:+,.0f}" for label,points in entries]
            lines.append("")
        modifiers = await get_modifs(c)
        if modifiers:
            lines += ["📊 Permanent modifiers", ""]
            lines += [f"• {key}: {value:+,.0f}%" for key,value in modifiers.items()]
            lines.append("")
        commander = f"@{un}" if un else ("No player" if not ptg else "No username")
        lines.append(f"👤 Commander: {commander}")
        return "\n".join(lines)
    L = [f"[🏳️] کشور: {c}", f"[👨‍💼] رئیس جمهور: {pr or '—'}", f"[📈] وضعیت اقتصادی: {co[2]}",
         f"[🚫] تحریمات: {'دارد' if st[7] else 'ندارد'}", f"[😃] رضایت مردمی: {st[6]}%", f"[‼️] امتیاز: {sc}",
         "Info:", co[11] or "—", "", "#بخش_اقتصادی_کشور:", "",
         f"[💰] خزانه: {st[0]:,.0f}$", f"[🛢] نفت: {st[1]:,.0f} بشکه", f"[🪨] فولاد: {st[2]:,.0f} تن",
         f"[⚙️] آلومینیوم: {st[3]:,.0f} تن", f"[📊] درآمد مالیات: {st[4]:,.0f}$", f"[💸] درآمد صادرات: {st[5]:,.0f}$",
         "", "🏢ساختمان‌ها🏢", ""]
    if b.get("bank",0)>0: L += [f"بانک مرکزی لول {b['bank']}", f"مزیت: {BANK_BENEFITS.get(b['bank'],'—')}", ""]
    if b.get("refinery",0)>0: L += [f"پالایشگاه نفت لول {b['refinery']}", f"بازدهی: {b['refinery']*10000:,.0f} بشکه", ""]
    if b.get("steel",0)>0: L += [f"مجتمع فولاد و صنایع سنگین لول {b['steel']}", f"بازدهی: {b['steel']*10} تن", ""]
    if b.get("aluminum",0)>0: L += [f"صنایع آلومینیوم سازی لول {b['aluminum']}", f"بازدهی: {b['aluminum']*10} تن", ""]
    if b.get("aviation",0)>0:
        lv = b["aviation"]; cap, pl = BUILDINGS["aviation"]["levels"][lv][3], BUILDINGS["aviation"]["levels"][lv][4]
        L += [f"دانشکده افسری لول {lv}", f"بازدهی: ظرفیت تربیت {cap} خلبان لول {pl} در هر نوبت", ""]
    for bid,name,restype,perlv,cmx,csx,mx in await get_custom_builds(c):
        lv = b.get(f"cb{bid}",0)
        if lv>0: L += [f"{name} لول {lv}", f"بازدهی: {perlv*lv:,.0f} {restype} در هر نوبت", ""]
    L += ["⚜️پادگان نظامی⚜️", ""]
    for cat in PERSONNEL_CATS: L.append(f"{cat}: {per.get(cat,0):,}")
    for lv in range(1,6): L.append(f"خلبان لول {lv}: {pil.get(lv,0)}")
    L.append("")
    groups = {"g":[],"a":[],"s":[],"m":[]}
    for n,q in units:
        cat = ccat.get(n, UNITS.get(n,(None,None,None,None,None,None,None,None,None,"g",""))[9])
        if cat == "d": cat = "g"
        groups.setdefault(cat,[]).append((n,q))
    for k in ("g","a","s","m"):
        if groups.get(k):
            L += [CAT_HEADERS[k], ""]
            for n,q in groups[k]: L.append(_fmt_unit(q,n,k))
            L.append("")
    ents = await list_score_entries(c)
    if ents:
        L += ["🏅 امتیازها:", ""]
        for lab,p in ents: L.append(f"{lab} = {p:+,.0f}")
        L.append("")
    mods = await get_modifs(c)
    if mods:
        L += ["📊 درصدهای دائمی:", ""]
        for k,vv in mods.items(): L.append(f"• {k}: {vv:+,.0f}%")
        L.append("")
    who = f"@{un}" if un else ("بدون پلیر" if not ptg else "بدون یوزرنیم")
    L.append(f"👤 فرمانده: {who}")
    return "\n".join(L)

async def barracks(c, language="fa"):
    per = await get_personnel(c); pil = await get_pilots(c)
    async with _db() as db:
        cur = await db.execute("SELECT unit,qty FROM c_units WHERE country=? AND qty>0",(c,)); units = await cur.fetchall()
        cur2 = await db.execute("SELECT name,cat FROM custom_units"); ccat = {r[0]:r[1] for r in await cur2.fetchall()}
    if language == "en":
        lines = [f"🪖 <b>{country_label(c, language)} Barracks</b>", "", "👥 Personnel", ""]
        lines += [f"• {PERSONNEL_EN[category]}: {per.get(category,0):,}" for category in PERSONNEL_CATS]
        lines += ["", "✈️ Pilots", ""]
        lines += [f"• Level {level}: {pil.get(level,0):,}" for level in range(1,6)]
        lines += ["", "🛡 Equipment", ""]
        groups = {"g":[],"d":[],"a":[],"s":[],"m":[]}
        for name,quantity in units:
            category = ccat.get(name, UNITS.get(name,(None,None,None,None,None,None,None,None,None,"g",""))[9])
            groups.setdefault(category,[]).append((name,quantity))
        for category in ("g","d","a","s","m"):
            if groups.get(category):
                lines += [CAT_HEADERS_EN[category], ""]
                lines += [html.escape(_fmt_unit_en(quantity,name,category)) for name,quantity in groups[category]]
                lines.append("")
        if not units: lines += ["— No equipment registered —", ""]
        return "\n".join(lines)
    L = [f"🪖 <b>پادگان {c}</b>", "", "👥 نیروی انسانی:", ""]
    for cat in PERSONNEL_CATS: L.append(f"• {cat}: {per.get(cat,0):,}")
    L += ["", "✈️ خلبان‌ها:", ""]
    for lv in range(1,6): L.append(f"• خلبان لول {lv}: {pil.get(lv,0)}")
    L += ["", "🛡 تجهیزات:", ""]
    groups = {"g":[],"a":[],"s":[],"m":[]}
    for n,q in units:
        cat = ccat.get(n, UNITS.get(n,(None,None,None,None,None,None,None,None,None,"g",""))[9])
        if cat == "d": cat = "g"
        groups.setdefault(cat,[]).append((n,q))
    for k in ("g","a","s","m"):
        if groups.get(k):
            L += [CAT_HEADERS[k], ""]
            for n,q in groups[k]: L.append(html.escape(_fmt_unit(q,n,k)))
            L.append("")
    if not units: L += ["— تجهیزاتی ثبت نشده —", ""]
    return "\n".join(L)

async def get_parliament_state(c):
    async with _db() as db:
        cur = await db.execute("SELECT parliament_state FROM c_state WHERE country=?",(c,)); r = await cur.fetchone()
        return r[0] if r and r[0] else ""
async def set_parliament_state(c, state):
    async with _db(write=True) as db:
        await db.execute("UPDATE c_state SET parliament_state=? WHERE country=?",(state,c)); await db.commit()

async def set_pilots(c, lv, v):
    if int(lv) not in range(1,6): raise ValueError("pilot level must be 1..5")
    async with _db(write=True) as db:
        await db.execute("INSERT OR REPLACE INTO c_pilots VALUES (?,?,?)",(c,int(lv),max(0,int(v)))); await db.commit()


async def adjust_res(c, f, delta):
    if f not in EDITABLE_RESOURCE_FIELDS: return False
    async with _db(write=True) as db:
        await db.execute(f"UPDATE c_state SET {f}={f}+? WHERE country=?",(delta,c)); await db.commit(); return True

async def set_building_level(c, bt, v):
    v = int(v)
    if v < 0: return False
    if bt.startswith("cb"):
        bid = int(bt[2:])
        async with _db(write=True) as db:
            cur = await db.execute("SELECT max_level FROM custom_builds WHERE id=?",(bid,)); r = await cur.fetchone()
            if not r: return False
            if v > r[0]: return False
            await db.execute("INSERT OR IGNORE INTO c_build VALUES (?,?,0)",(c,bt))
            await db.execute("UPDATE c_build SET level=? WHERE country=? AND btype=?",(v,c,bt)); await db.commit(); return True
    if bt in ("engineer","aviation","bank"):
        if v > 5: return False
    else:
        co = await get_country(c)
        mx = {"refinery":co[3],"steel":co[4],"aluminum":co[5]}.get(bt)
        if mx is None: return False
        if v > mx: return False
    async with _db(write=True) as db:
        await db.execute("INSERT OR IGNORE INTO c_build VALUES (?,?,0)",(c,bt))
        await db.execute("UPDATE c_build SET level=? WHERE country=? AND btype=?",(v,c,bt)); await db.commit()
    return True

async def set_units(c, unit, v):
    v = max(0, int(v))
    async with _db(write=True) as db:
        if v == 0:
            await db.execute("DELETE FROM c_units WHERE country=? AND unit=?",(c,unit))
        else:
            await db.execute("INSERT OR REPLACE INTO c_units VALUES (?,?,?)",(c,unit,v))
        await db.commit()
async def get_unit_qty(c, unit):
    async with _db() as db:
        cur = await db.execute("SELECT qty FROM c_units WHERE country=? AND unit=?",(c,unit)); r = await cur.fetchone(); return r[0] if r else 0
async def set_score(c,cat,v):
    async with _db(write=True) as db:
        await db.execute("INSERT OR REPLACE INTO scores VALUES (?,?,?)",(c,cat,int(v))); await db.commit()
async def get_score_cat(c,cat):
    async with _db() as db:
        cur = await db.execute("SELECT pts FROM scores WHERE country=? AND cat=?",(c,cat)); r = await cur.fetchone(); return r[0] if r else 0
async def scores_detail(c):
    async with _db() as db:
        cur = await db.execute("SELECT cat,pts FROM scores WHERE country=? AND pts!=0 ORDER BY cat",(c,)); return await cur.fetchall()
async def add_score_entry(c,label,pts):
    async with _db(write=True) as db:
        await db.execute("INSERT INTO score_entries (country,label,pts) VALUES (?,?,?)",(c,label,pts)); await db.commit()
async def list_score_entries(c):
    async with _db() as db:
        cur = await db.execute("SELECT label,pts FROM score_entries WHERE country=? ORDER BY id",(c,)); return await cur.fetchall()

async def clear_media(k):
    async with _db(write=True) as db:
        await db.execute("DELETE FROM media_assets WHERE key=?",(k,)); await db.commit()

async def push_undo(admin_tg, label, kind, **args):
    async with _db(write=True) as db:
        cur = await db.execute("INSERT INTO undo_log (admin_tg,label,kind,args) VALUES (?,?,?,?)",(admin_tg,label,kind,json.dumps(args,ensure_ascii=False,separators=(",", ":"))))
        await db.commit(); return cur.lastrowid
async def get_undo(eid):
    async with _db() as db:
        cur = await db.execute("SELECT id,admin_tg,label,kind,args FROM undo_log WHERE id=?",(eid,)); r = await cur.fetchone()
        if not r: return None
        return (r[0],r[1],r[2],r[3],json.loads(r[4]))
async def list_undo(admin_tg, lim=6):
    async with _db() as db:
        cur = await db.execute("SELECT id,label,kind,created_at FROM undo_log WHERE admin_tg=? ORDER BY id DESC LIMIT ?",(admin_tg,lim)); return await cur.fetchall()
async def del_undo(eid):
    async with _db(write=True) as db:
        await db.execute("DELETE FROM undo_log WHERE id=?",(eid,)); await db.commit()
async def del_last_score_entry(c):
    async with _db(write=True) as db:
        cur = await db.execute("SELECT id FROM score_entries WHERE country=? ORDER BY id DESC LIMIT 1",(c,)); r = await cur.fetchone()
        if r: await db.execute("DELETE FROM score_entries WHERE id=?",(r[0],))
        await db.commit()
async def del_custom_build_bid(bid):
    async with _db(write=True) as db:
        await db.execute("DELETE FROM custom_builds WHERE id=?",(bid,))
        await db.execute("DELETE FROM c_build WHERE btype=?",(f"cb{bid}",))
        await db.commit()
async def get_units_dict(c):
    async with _db() as db:
        cur = await db.execute("SELECT unit,qty FROM c_units WHERE country=?",(c,)); return {r[0]:r[1] for r in await cur.fetchall()}
async def building_yield_desc(c, bt, lv, language="fa"):
    if lv <= 0: return "—"
    if language == "en":
        if bt == "refinery": return f"{lv*10000:,} barrels of oil per turn"
        if bt == "steel": return f"{lv*10:,} tonnes of steel (uses {lv*1500:,} barrels of oil)"
        if bt == "aluminum": return f"{lv*10:,} tonnes of aluminum (uses {lv*2500:,} barrels of oil)"
        if bt == "aviation":
            level = min(lv, 5)
            capacity, pilot_level = BUILDINGS["aviation"]["levels"][level][3:5]
            return f"Trains {capacity} level-{pilot_level} pilots per turn"
        if bt == "bank": return BANK_BENEFITS_EN.get(lv, "—")
        if bt == "engineer": return f"{lv*50} engineers"
        if bt.startswith("cb"):
            bid = int(bt[2:])
            async with _db() as connection:
                cursor = await connection.execute("SELECT name,restype,per_level FROM custom_builds WHERE id=?", (bid,))
                row = await cursor.fetchone()
            if row: return f"{row[2]*lv:,.0f} {row[1]} per turn ({row[0]})"
        return "—"
    if bt == "refinery": return f"{lv*10000:,} بشکه نفت در هر نوبت"
    if bt == "steel": return f"{lv*10:,} تن فولاد (انرژی {lv*1500:,} بشکه)"
    if bt == "aluminum": return f"{lv*10:,} تن آلومینیوم (انرژی {lv*2500:,} بشکه)"
    if bt == "aviation":
        level = min(lv,5); cap, pl = BUILDINGS["aviation"]["levels"][level][3], BUILDINGS["aviation"]["levels"][level][4]
        return f"تربیت {cap} خلبان لول {pl} در هر نوبت"
    if bt == "bank": return BANK_BENEFITS.get(lv, "—")
    if bt == "engineer": return f"{lv*50} نفر مهندس"
    if bt.startswith("cb"):
        bid = int(bt[2:])
        async with _db() as db:
            cur = await db.execute("SELECT name,restype,per_level FROM custom_builds WHERE id=?",(bid,)); r = await cur.fetchone()
        if r: return f"{r[2]*lv:,.0f} {r[1]} در هر نوبت ({r[0]})"
    return "—"

async def preview_yield(c, language="fa"):
    """Simulate the real turn and roll it back before returning the preview."""
    async with _db(write=True) as connection:
        cursor = await connection.execute(
            "SELECT money,oil,steel,aluminum,satisfaction,loan_rem,parliament_state "
            "FROM c_state WHERE country=?", (c,)
        )
        before = await cursor.fetchone()
        if before is None:
            return "Country not found." if language == "en" else "کشور یافت نشد."
        pilots_before = await connection.execute(
            "SELECT COALESCE(SUM(qty),0) FROM c_pilots WHERE country=?", (c,)
        )
        pilot_count_before = (await pilots_before.fetchone())[0]
        delta = await _apply_yield_tx(connection, c)
        cursor = await connection.execute(
            "SELECT money,oil,steel,aluminum,satisfaction,loan_rem,parliament_state "
            "FROM c_state WHERE country=?", (c,)
        )
        after = await cursor.fetchone()
        pilots_after = await connection.execute(
            "SELECT COALESCE(SUM(qty),0) FROM c_pilots WHERE country=?", (c,)
        )
        pilot_count_after = (await pilots_after.fetchone())[0]
        await connection.rollback()

    if language == "en":
        lines = [
            f"📈 Turn preview — {country_label(c, language)}",
            f"💰 Treasury: {before[0]:,.0f} → {after[0]:,.0f} ({delta[0]:+,.0f})",
            f"🛢 Oil: {before[1]:,.0f} → {after[1]:,.0f} ({delta[1]:+,.0f})",
            f"🪨 Steel: {before[2]:,.0f} → {after[2]:,.0f} ({delta[2]:+,.0f})",
            f"⚙️ Aluminum: {before[3]:,.0f} → {after[3]:,.0f} ({delta[3]:+,.0f})",
            f"😃 Satisfaction: {before[4]}% → {after[4]}%",
            f"✈️ Pilots: {pilot_count_before:,} → {pilot_count_after:,}",
            f"🏦 Loan payments remaining: {before[5]} → {after[5]}",
            "ℹ️ This is a sample using the current rules and a random tax draw. "
            "The actual turn may differ if the draw or game state changes.",
        ]
    else:
        lines = [
            f"📈 پیش‌نمایش نوبت — {c}",
            f"💰 خزانه: {before[0]:,.0f} ← {after[0]:,.0f} ({delta[0]:+,.0f})",
            f"🛢 نفت: {before[1]:,.0f} ← {after[1]:,.0f} ({delta[1]:+,.0f})",
            f"🪨 فولاد: {before[2]:,.0f} ← {after[2]:,.0f} ({delta[2]:+,.0f})",
            f"⚙️ آلومینیوم: {before[3]:,.0f} ← {after[3]:,.0f} ({delta[3]:+,.0f})",
            f"😃 رضایت: {before[4]}٪ ← {after[4]}٪",
            f"✈️ خلبان‌ها: {pilot_count_before:,} ← {pilot_count_after:,}",
            f"🏦 اقساط باقی‌مانده: {before[5]} ← {after[5]}",
            "ℹ️ این نمونه با قوانین فعلی و یک مالیات تصادفی محاسبه شده است. "
            "نوبت واقعی با تغییر قرعهٔ مالیات یا وضعیت بازی ممکن است متفاوت باشد.",
        ]
    return "\n".join(lines)

async def get_modifs(c):
    async with _db() as db:
        await db.execute("CREATE TABLE IF NOT EXISTS modifs (country TEXT, target TEXT, pct REAL DEFAULT 0, PRIMARY KEY(country,target))")
        cur = await db.execute("SELECT target,pct FROM modifs WHERE country=?",(c,)); return {r[0]:r[1] for r in await cur.fetchall()}
async def set_modif(c,target,pct):
    async with _db() as db:
        await db.execute("CREATE TABLE IF NOT EXISTS modifs (country TEXT, target TEXT, pct REAL DEFAULT 0, PRIMARY KEY(country,target))")
        if pct == 0: await db.execute("DELETE FROM modifs WHERE country=? AND target=?",(c,target))
        else: await db.execute("INSERT OR REPLACE INTO modifs VALUES (?,?,?)",(c,target,pct))
        await db.commit()

async def get_available_units_for_country(c):
    unit_map = await units_map(c)
    return [
        {
            "name": name,
            "cost_money": values["money"],
            "cost_steel": values["steel"],
            "cost_alu": values["alu"],
            "batch": values["batch"],
            "cat": values["cat"],
            "desc": values["desc"],
            "shot_cost": values.get("shot_cost", 0),
            "is_custom": name not in UNITS,
        }
        for name, values in unit_map.items()
    ]

async def kick_player(c):
    pr, ptg, un = await get_meta(c)
    if ptg:
        async with _db() as db:
            # فقط کشور را خالی کن، مسدود نکن
            await db.execute("UPDATE users SET country=NULL WHERE tg_id=?", (ptg,))
            await db.execute("UPDATE c_meta SET player_tg=NULL, username='' WHERE country=?", (c,))
            await db.commit()
    return bool(ptg)
