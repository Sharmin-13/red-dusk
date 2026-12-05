from __future__ import annotations

import asyncio
import html
import logging
import logging.handlers
import math
import random
import secrets
import sqlite3
from decimal import Decimal, InvalidOperation

from aiogram import Bot, Dispatcher, F
from aiogram.client.session.aiohttp import AiohttpSession
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.types import (
    BotCommand,
    CallbackQuery,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    KeyboardButton,
    Message,
    ReplyKeyboardMarkup,
    Update,
)

import db
from config import load_settings

SETTINGS = load_settings(require_token=False)
BOT_TOKEN = SETTINGS.bot_token
ADMIN_CODE = SETTINGS.admin_bootstrap_code
CHANNELS = SETTINGS.channels

LOGGER = logging.getLogger("reddusk")
bot = None
dp = Dispatcher(storage=MemoryStorage())

class Reg(StatesGroup): code=State()
class P(StatesGroup):
    tweet=State(); lq=State(); add_role=State()
    missile_point=State(); missile_count=State()
    march_src=State(); march_dst=State(); march_hr=State(); march_forces=State()
    tga=State(); tgr=State(); tga2=State()
class A(StatesGroup):
    media=State(); mkey=State(); eval_=State(); pr=State(); pe=State()
    inf=State(); cap=State(); sc=State(); slog=State(); blv_state=State(); ue_state=State()
    reset_confirm=State(); kick_confirm=State(); wipe_confirm=State()
    ab_name=State(); ab_restype=State(); ab_per=State(); ab_cost=State(); ab_max=State()
    opec_price=State(); parl_state=State(); modif_pct=State(); shop_item=State()

def rkb(rows): return ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text=t) for t in r] for r in rows], resize_keyboard=True)
def ikb(p): return InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text=t, callback_data=c)] for t,c in p])
def ikb2(p):
    rows = [list(p[i:i+2]) for i in range(0, len(p), 2)]
    return InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text=t, callback_data=c) for t,c in r] for r in rows])
def ikb3(p):
    rows = [list(p[i:i+3]) for i in range(0, len(p), 3)]
    return InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text=t, callback_data=c) for t,c in r] for r in rows])
def ckb(): return ikb([("❌ لغو / Cancel","cancel_op")])
def fmt(n): return f"{n:,.0f}"
def _chat_of(x):
    m = getattr(x, "message", x)
    return getattr(m, "chat", None)
def pk(x):
    return None  # ReplyKeyboard حذف شد؛ همه دکمه‌ها inline
def ak(x):
    c = _chat_of(x); return AKB if (c is None or c.type == "private") else None
async def cans(cb):
    try: await cb.answer()
    except Exception: pass
def _early(cb):
    try: asyncio.create_task(cb.answer())
    except Exception: pass
def later(coro):
    async def _wrap():
        try: await coro
        except Exception as e: print(f"⚠️ bg: {e}")
    return asyncio.create_task(_wrap())
async def notify_admin(aid, text):
    try: await bot.send_message(aid, text, parse_mode="HTML")
    except Exception: pass
async def delmsg(cb):
    try: await cb.message.delete()
    except Exception: pass
async def safe_send(cb, text, kb=None):
    parts = [text[i:i+4000] for i in range(0, len(text), 4000)] or ["—"]
    for i,p in enumerate(parts):
        try: await cb.message.answer(p, reply_markup=(kb if i==0 else None))
        except Exception: pass

async def _after_tweet(m, full):
    ch = CHANNELS.get("tweet")
    if not ch or not bot: return
    try:
        if getattr(m, "photo", None): await bot.send_photo(ch, m.photo[-1].file_id, caption=full, parse_mode="HTML")
        elif getattr(m, "video", None): await bot.send_video(ch, m.video.file_id, caption=full, parse_mode="HTML")
        else: await bot.send_message(ch, full, parse_mode="HTML")
    except Exception:
        try: await bot.send_message(ch, full, parse_mode="HTML")
        except Exception: pass

def _normalized_number(value):
    if value is None:
        return None
    text = str(value).strip()
    for index, digit in enumerate("۰۱۲۳۴۵۶۷۸۹"):
        text = text.replace(digit, str(index))
    for index, digit in enumerate("٠١٢٣٤٥٦٧٨٩"):
        text = text.replace(digit, str(index))
    text = text.replace(" ", "").replace("٬", "").replace("٫", ".")
    if "," in text and "." in text:
        text = text.replace(",", "")
    elif "," in text:
        parts = text.split(",")
        text = "".join(parts) if len(parts) > 2 or len(parts[-1]) == 3 else ".".join(parts)
    if text.count(".") > 1:
        text = text.replace(".", "")
    elif text.count(".") == 1 and len(text.rsplit(".", 1)[1]) == 3:
        text = text.replace(".", "")
    return text


def parse_float(s):
    text = _normalized_number(s)
    if not text:
        return None
    try:
        value = Decimal(text)
    except InvalidOperation:
        return None
    if not value.is_finite():
        return None
    try:
        number = float(value)
    except OverflowError:
        return None
    return number if math.isfinite(number) else None


def parse_num(s):
    value = parse_float(s)
    if value is None or not float(value).is_integer():
        return None
    return int(value)
def parse_signed(s):
    """برمی‌گرداند (مقدار, حالت) که حالت یکی است: abs (جایگزین)، rel (جمع/تفریق)، pct (درصد از مقدار فعلی)"""
    if s is None: return None, "abs"
    t = str(s).strip()
    pct = False
    if t.endswith("%") or t.endswith("٪"):
        t = t[:-1].strip(); pct = True
    neg = False; rel = False
    if t.startswith("+"): t = t[1:]; rel = True
    elif t.startswith("-"): t = t[1:]; neg = True; rel = True
    elif t.endswith("+"): t = t[:-1]; rel = True
    elif t.endswith("-"): t = t[:-1]; neg = True; rel = True
    v = parse_float(t)
    if v is None: return None, "abs"
    v = -v if neg else v
    if pct: return v, "pct"
    return (v, "rel") if rel else (v, "abs")

PKB = rkb([
    ["📜 برگه کشور / Country Sheet","🏭 ساخت و ارتقا / Build"],
    ["⚔️ اقدام نظامی / Military","🤝 دیپلماسی / Diplomacy"],
    ["🪖 پادگان / Barracks","❓ راهنما / Help"]
])
AKB = rkb([["پنل ادمین / Admin Panel"]])
PLAYER_MENUS = {
    "fa": [("📜 برگه","pm_sheet"),("🏭 ساخت","pm_build"),("⚔️ نظامی","pm_war"),("🤝 دیپلماسی","pm_diplo"),("🪖 پادگان","pm_barr"),("❓ راهنما","pm_help")],
    "en": [("📜 Country Sheet","pm_sheet"),("🏭 Build","pm_build"),("⚔️ Military","pm_war"),("🤝 Diplomacy","pm_diplo"),("🪖 Barracks","pm_barr"),("❓ Help","pm_help")],
}
ADMIN_MENUS = {
    "fa": [("🎮 مدیریت","am_game"),("📋 کشورها","am_countries"),("⚔️ رویدادها","am_events"),("📊 اقتصاد","am_econ"),("🔐 امنیت","am_sec"),("↩️ بازگردانی","undo_menu"),("❓ راهنما","am_help")],
    "en": [("🎮 Game Control","am_game"),("📋 Countries","am_countries"),("⚔️ Events","am_events"),("📊 Economy","am_econ"),("🔐 Security","am_sec"),("↩️ Undo","undo_menu"),("❓ Help","am_help")],
}
PM_MENU = PLAYER_MENUS["fa"]
AM_MENU = ADMIN_MENUS["fa"]


async def language_of(update) -> str:
    user = getattr(update, "from_user", None)
    if user is None and getattr(update, "message", None):
        user = update.message.from_user
    return await db.get_language(user.id) if user else SETTINGS.default_language


async def localized(update, fa: str, en: str) -> str:
    return fa if await language_of(update) == "fa" else en


DB_MESSAGES_EN = {
    "نیاز به بانک لول 2": "A level-2 bank is required.",
    "کشور یافت نشد": "Country not found.",
    "وام قبلی باز نشده": "An earlier loan is still active.",
    "وام 100 میلیون دلار دریافت شد. بازپرداخت 50 میلیون در هر نوبت.": "You received a $100M loan. $50M will be repaid each turn.",
    "ترید یافت نشد": "Trade not found.",
    "این ترید قبلاً بسته شده است": "This trade is already closed.",
    "منبع نامعتبر است": "Invalid resource.",
    "طرف این ترید نیستی": "You are not a party to this trade.",
    "منابع کشور پیشنهاددهنده کافی نیست": "The offering country has insufficient resources.",
    "منابع کشور طرف مقابل کافی نیست": "The other country has insufficient resources.",
    "ترید تکمیل و منابع جابه‌جا شد": "Trade completed and resources transferred.",
    "تایید شد. منتظر تایید طرف مقابل": "Confirmed. Awaiting the other country's confirmation.",
    "کشور ثبت نشده است": "No country is registered.",
    "آگهی وجود ندارد": "Listing not found.",
    "نمی‌توانی از خودت بخری": "You cannot buy your own listing.",
    "پول کافی نیست": "Insufficient funds.",
}


async def localized_db_message(update, message: str) -> str:
    return DB_MESSAGES_EN.get(message, message) if await language_of(update) == "en" else message


async def player_menu(update):
    return PLAYER_MENUS[await language_of(update)]


async def admin_menu(update):
    return ADMIN_MENUS[await language_of(update)]
SC_CATS = [("economic","💰 اقتصادی"),("internal","🏠 داخلی"),("external","🌍 خارجی"),("security","🛡 امنیت"),("senate","🏛 سنا"),("assassination","🎯 ترور"),("battle","⚔️ نبرد")]
SC_CATS_EN = {"economic":"💰 Economic", "internal":"🏠 Internal", "external":"🌍 Foreign", "security":"🛡 Security", "senate":"🏛 Senate", "assassination":"🎯 Assassination", "battle":"⚔️ Battle"}

HELP_P = {
 "sheet": """📜 <b>برگه کشور</b>
شناسنامه کامل کشور تو در یک پیام:
• بالا: کشور، رئیس جمهور، اقتصاد، تحریم، رضایت، امتیاز و اینفو
• وسط: خزانه، نفت، فولاد، آلومینیوم، درآمدها، ساختمان‌ها با بازدهی
• پایین: پادگان، خلبان‌ها، تجهیزات دسته‌بندی‌شده، امتیازها و درصدهای دائمی
بعد از هر ساخت، ترید، بازدهی یا تغییر ادمین خودکار به‌روز می‌شود.""",
 "build": """🏭 <b>ساخت و ارتقا</b>
۱) ساختمان‌ها: پالایشگاه، فولاد، آلومینیوم، هوانوردی، بانک.
هر ارتقا هزینه را همان لحظه کم می‌کند و بازدهی جدید را نشانت می‌دهد.
فولاد و آلومینیوم انرژی نفتی می‌خواهند؛ بدون نفت تولید می‌ایستد.
۲) یونیت‌ها: پنج دسته (زمینی، پدافند، هوایی، دریایی، موشکی).
هر ساخت یک گردان (۵)، بسته (۱۰) یا واحد اضافه می‌کند.
خلبان شرط ساخت نیست؛ خلبان از دانشکده و پنل ادمین می‌آید.""",
 "war": """⚔️ <b>اقدام نظامی</b>
۱) حمله موشکی: کشور هدف، موشک، نقطه، تعداد. موشک و هزینه کسر می‌شود؛ اعلام عمومی با ویدیو.
۲) لشکرکشی: نوع، مبدأ، مقصد، ساعت، و در آخر نیروهای اعزامی.
🔒 نیروهای اعزامی هرگز در کانال نمی‌رود؛ فقط ادمین‌ها می‌بینند.
در کانال فقط نوع لشکرکشی، مسیر، ساعت و یوزرنیم فرمانده است.""",
 "diplo": """🤝 <b>دیپلماسی</b>
• ترید: تبادل منابع با تایید دوطرفه
• تریدهای معلق: تایید یا لغو پیشنهادها
• بازار سیاه: خرید و فروش تجهیزات
• بیانیه: متن تا ۴۰۹۶ حرف، با رسانه تا ۱۰۲۴ حرف
• رول/سناریو: کنش داستانی؛ ادمین می‌خواند و امتیاز می‌دهد
• وام بانکی: ۱۰۰ میلیون با بانک لول ۲""",
 "barracks": """🪖 <b>پادگان</b>
نیروی انسانی (شبه‌نظامی، وظیفه، اسنایپر، ویژه، نخبه)، خلبان‌های لول ۱ تا ۵ و تجهیزات دسته‌بندی‌شده.
نیروها و خلبان‌ها را ادمین تنظیم می‌کند یا از دانشکده می‌آیند؛ تجهیزات را خودت می‌سازی.""",
 "tweet": """📢 <b>بیانیه</b>
یک پیام بفرست: متن خالی یا رسانه با کپشن.
سقف: بدون رسانه ۴۰۹۶ حرف، با رسانه ۱۰۲۴ حرف.
بلندتر باشد ارسال نمی‌شود و دقیق می‌گوییم چقدر جا داری.
سربرگ خودکار: کشور، ساید، یوزرنیم تو.""",
 "role": """🎭 <b>رول و سناریو</b>
کنش داستانی کشور: اقتصادی، داخلی، خارجی، امنیتی، سنا، ترور، نبرد.
مسیر: دیپلماسی → رول/سناریو → نوع → متن.
متن کامل ذخیره می‌شود؛ ادمین همان لحظه نوتیف می‌گیرد و امتیاز می‌دهد.""",
 "rules": """📜 <b>قوانین پایه</b>
۱. یونیت مخصوص کشور یا ساید
۲. بازدهی فقط با دکمه ادمین
۳. سقف ارتقا کشوری
۴. تحریم = صادرات صفر (مگر بانک ۳)
۵. جنگ = صادرات ۲۵-٪ و قطع سود بانک ۴
۶. گردان ۵، بسته ۱۰، واحد ۱
۷. قوانین سرور بازی و مجوز متن‌باز مخزن را رعایت کن
۸. اعلام جنگ و لشکرکشی با پلیر
۹. بدون نفت، فولاد/آلومینیوم صفر
۱۰. اوپک پاداش نفتی دارد
۱۱. پارلمان اثر مکانیکی دارد
۱۲. نیروهای لشکرکشی محرمانه است""",
}

HELP_A = {
 "game": """🎮 <b>مدیریت بازی</b>
🔑 تولید کد: کد یک‌بار مصرف؛ کد جدید پلیر قبلی را بیرون می‌کند
📃 کدهای فعال
💰 اعطای بازدهی: با تایید دومرحله‌ای و دکمه ↩️ برگرداندن کل نوبت
🔥 کسر سوخت هفتگی: با تایید
⏯️ روشن/خاموش: خاموش = فقط ادمین
🛢️ قیمت نفت اوپک
↩️ برگشت آخرین کارها: تاریخچه Undo خودت""",
 "countries": """📋 <b>کشورها</b>
برگه، منابع (عدد/مثبت/منفی/درصد)، تحریم/جنگ، رئیس جمهور، پادگان و خلبان‌ها، تجهیزات (اضافه/کم هر یونیت)، امتیازدهی دکمه‌ای، پیش‌نمایش بازدهی، درصدهای دائمی، اینفو، لول ساختمان (➕/➖/دلخواه)، سقف ارتقا، ساید، تولیدی سفارشی، رول‌ها (خواندن کامل + امتیاز + حذف)، پارلمان، ریست و اخراج (با کد تایید).
زیر هر تغییر دکمه ↩️ برگردان هست.""",
 "events": """⚔️ <b>رویدادها و رسانه</b>
🎬 مدیریت رسانه: ویدیو برای هر نوع لشکرکشی هر ساید و هر موشک
🚫 لیست سیاه بیانیه
🪖 لاگ ارتش‌ها: متن کامل لشکرکشی‌ها با نیروهای اعزامی؛ فقط ادمین؛ حذف تکی""",
 "econ": """📊 <b>اقتصاد و امتیاز</b>
🏅 امتیازدهی: دسته با دکمه، عدد با مثبت/منفی/درصد؛ ثبت نوشتاری در برگه
📊 جدول امتیاز با ریز دسته‌ها
📦 تریدها، 📋 لاگ‌ها با فیلتر و حذف، 🔍 جستجو""",
 "security": """🔐 <b>امنیت و ریست</b>
🔄 ریست کشور (RESET_CONFIRM)
🚫 اخراج پلیر (KICK_CONFIRM)
💣 ریست کامل (WIPE_ALL)
فقط این سه داده پاک می‌کنند؛ بقیه عملیات هرگز داده را پاک نمی‌کند.""",
 "admin_help": """📖 <b>راهنمای کامل ادمین</b>
🔑 کد: مدیریت بازی → تولید کد → کشور. کد جدید پلیر قبلی را مسدود می‌کند.
📋 کار روزانه: کشورها → کشور؛ همه تنظیمات آنجا است.
💰 نوبت: اعطای بازدهی با تایید؛ ↩️ کل نوبت قابل برگشت است (دقیقاً همان دلتاها).
🎭 رول: نوتیف آنی؛ متن کامل در پنل کشور؛ امتیاز و حذف زیر هر رول.
🏅 امتیاز: دسته با دکمه؛ عدد با مثبت/منفی/درصد؛ هر ثبت یک خط در برگه.
📊 درصدهای دائمی: در هر اعطای بازدهی اعمال می‌شوند؛ قابل جمع و حذف.
⚔️ محرمانگی: نیروهای لشکرکشی فقط لاگ ادمین و DM ادمین‌ها.
👥 گروه‌ها: کیبورد بزرگ هرگز در گروه باز نمی‌شود؛ منوی هر کس زیر پیام خودش است؛ پیام‌های منویی قبلی خودکار حذف می‌شوند؛ Undo هر کار فقط برای همان ادمینی است که انجامش داده (در گروه با دو ادمین، هر کس فقط کار خودش را برمی‌گرداند).
🔢 اعداد: فارسی/عربی/انگلیسی با کاما یا نقطه.
↩️ Undo: زیر هر عملیات + منوی تاریخچه؛ تایید دومرحله‌ای.""",
}

HELP_P_EN = {
 "sheet": """📜 <b>Country Sheet</b>
Your country's complete live profile: government and status at the top; treasury, resources, income, and buildings in the middle; personnel, pilots, equipment, scores, permanent modifiers, and commander at the bottom. It refreshes after builds, trades, turns, and admin edits.""",
 "build": """🏭 <b>Build and Upgrade</b>
Upgrade the refinery, steel complex, aluminum works, engineering school, aviation academy, and central bank. Every upgrade validates and deducts its cost atomically. Steel and aluminum need oil for energy. Build ground, air-defense, air, naval, and missile units in the batch size shown for each item.""",
 "war": """⚔️ <b>Military Action</b>
Missile strike: choose a country, an owned missile, a target point, and a positive count. Ammunition and shot cost are deducted together before publication. Secret march: enter type, origin, destination, ETA, and force manifest. The public channel sees the route and commander; only administrators receive the force manifest.""",
 "diplo": """🤝 <b>Diplomacy</b>
Create a two-country resource trade, review pending confirmations, use the equipment market, publish a press statement, submit roleplay/scenario actions for review, or request a bank loan. Trades settle only after both countries confirm and both balances pass a final locked check.""",
 "barracks": """🪖 <b>Barracks</b>
Review militia, conscripts, snipers, special and elite forces; pilot levels 1–5; and equipment grouped by service. Buildings and admin operations can add personnel and pilots; construction adds equipment.""",
 "tweet": """📢 <b>Press Statement</b>
Send text, a photo, or a video with a caption. Text-only statements allow up to 4,096 characters; media captions allow up to 1,024. The bot escapes user text and adds the country, side, and commander header.""",
 "role": """🎭 <b>Roleplay and Scenarios</b>
Submit an economic, internal, external, security, senate, assassination, or battle action. The full text is stored for administrator review and can receive a category score.""",
 "rules": """📜 <b>Core Rules</b>
1. Units may be country- or faction-specific.
2. Administrators trigger turns and upkeep.
3. Country upgrade caps apply.
4. Sanctions stop exports unless Central Bank level 3 preserves 20%.
5. War reduces exports by 25% and disables level-4 bank interest.
6. Batch sizes are defined per unit.
7. Oil powers steel and aluminum production.
8. OPEC members receive price-based refinery revenue.
9. Parliament states affect turn calculations.
10. March force manifests remain private to administrators.""",
}

HELP_A_EN = {
 "game": """🎮 <b>Game Control</b>
Generate a one-time country code, list active codes, run an atomic turn for every country, deduct equipment upkeep, pause player actions, set the OPEC oil price, and review your own Undo history. A new country code invalidates its previous code and detaches the previous commander in one transaction.""",
 "countries": """📋 <b>Country Control</b>
Inspect a sheet; edit resources with absolute, relative, or percentage input; toggle sanctions and war; change president, personnel, pilots, equipment, scores, permanent modifiers, information, building levels and caps, faction, custom production, roleplay entries, and parliament state. Destructive reset and kick actions require typed confirmation.""",
 "events": """⚔️ <b>Events and Media</b>
Store optional Telegram video file IDs for march and missile announcements, manage the statement blacklist, and inspect private army logs. Invalid media gracefully falls back to text.""",
 "econ": """📊 <b>Economy and Score</b>
Assign category scores, view the leaderboard and category breakdown, inspect trades, filter logs, and search events. Trade settlement is locked, balance-checked, and idempotent.""",
 "security": """🔐 <b>Security and Reset</b>
RESET_CONFIRM resets one country's mutable game state. KICK_CONFIRM detaches its commander without deleting the user. WIPE_ALL clears runtime game activity and reseeds the 32-country template. Keep the shared bootstrap code disabled when INITIAL_ADMIN_IDS is configured.""",
 "admin_help": """📖 <b>Administrator Guide</b>
Use Game Control for registration codes and turns; Countries for day-to-day edits; Events for media and private march records; Economy for scores, trades, and logs; Security only for confirmed destructive actions. Undo records are scoped to the administrator who created them. Group callbacks are checked against the clicking account, not the message author. Persian, Arabic, and Latin digits are accepted; amounts must satisfy each operation's positive-value rules.""",
}

@dp.update.outer_middleware()
async def gate(handler, event: Update, data):
    u = event.message.from_user if event.message else (event.callback_query.from_user if event.callback_query else None)
    if u: await db.capture(u.id, u.username, u.full_name)
    if await db.get_setting("bot_active","1")=="0":
        if u and not await db.is_admin(u.id): return None
    return await handler(event, data)

GUARD = ("cs_","sh_","ed_","edr_","fl_","fls_","flw_","pr_","pe_","pec_","ppl_","inf_","cap_","capb_","capv_","sd_","sn_","gc_","ag_","ev_","md_","bl_","ec_","sc_","scc_","rs_","kk_","wa_","rld_","crl_","rsc_","ab_","dl_","lg_","op_","pp_","ps_","blv_","blvb_","sec_","uq_","uqc_","uqu_","am_","undo_","undox_","blvp_","blvm_","blvw_","py_","mdf_","mdft_","agy_","agf_","shop_","shopc_","sha_","shc_","sht_","bk_econ","bk_events")
PRIVATE_ADMIN_CALLBACKS = {"ag_l", "ev_a", "ec_t", "ec_l", "ec_q", "undo_menu"}
PRIVATE_ADMIN_PREFIXES = ("gc_", "crl_", "lg_", "dl_", "undo_", "undox_", "sec_", "rs_", "kk_", "wa_")
PLAYER_CALLBACKS = {"pm_sheet", "pm_barr", "pm_build", "pm_war", "pm_diplo", "bm_b", "bm_u", "wm_m", "wm_l", "dm_l", "dm_w", "dm_r", "dm_t", "dm_p", "dm_m", "sell_new", "bk_build", "bk_war", "bk_diplo"}
PLAYER_PREFIXES = ("up_", "bcat_", "bd_", "ms_", "mu_", "mc_", "rl_", "tr_", "tfg_", "tgr_", "tc_", "tx_", "sl_", "buy_")
@dp.update.outer_middleware()
async def admin_guard(handler, event: Update, data):
    cb = getattr(event, "callback_query", None)
    message = getattr(event, "message", None)
    actor = cb.from_user if cb else (message.from_user if message else None)
    needs_admin = bool(cb and cb.data and cb.data.startswith(GUARD))
    if cb and cb.data in {"help_admin", "help_game", "help_countries", "help_events", "help_econ", "help_security"}:
        needs_admin = True
    state = data.get("state")
    if state is not None:
        current_state = await state.get_state()
        needs_admin = needs_admin or bool(current_state and current_state.startswith("A:"))
    if needs_admin and (not actor or not await db.is_admin(actor.id)):
        if cb:
            try: await cb.answer("⛔ دسترسی غیرمجاز", show_alert=True)
            except Exception: pass
        return None
    if cb and cb.message and cb.message.chat.type != "private":
        if cb.data in PRIVATE_ADMIN_CALLBACKS or cb.data.startswith(PRIVATE_ADMIN_PREFIXES):
            await cb.answer("🔒 این بخش فقط در گفت‌وگوی خصوصی باز می‌شود / Open this in private chat", show_alert=True)
            return None
    return await handler(event, data)


@dp.update.outer_middleware()
async def player_guard(handler, event: Update, data):
    callback = getattr(event, "callback_query", None)
    if callback and callback.data and (
        callback.data in PLAYER_CALLBACKS or callback.data.startswith(PLAYER_PREFIXES)
    ):
        if not await mycountry(callback.from_user.id):
            await callback.answer("🔒 ابتدا در چت خصوصی با /start ثبت‌نام کن. / Register with /start in private chat.", show_alert=True)
            return None
    return await handler(event, data)

async def mycountry(tg):
    u = await db.get_user(tg); return u[1] if u and not u[5] else None
async def rm_kb(m: Message):
    """حذف کیبورد بزرگ از چت"""
    try:
        from aiogram.types import ReplyKeyboardRemove
        await m.answer("‎", reply_markup=ReplyKeyboardRemove())
    except Exception: pass

@dp.message(Command("cancel"))
async def ccancel(m: Message, state: FSMContext):
    await state.clear(); await m.answer("❌ لغو شد.", reply_markup=pk(m))
@dp.callback_query(F.data=="cancel_op")
async def ccancel2(cb: CallbackQuery, state: FSMContext):
    await state.clear(); await cb.message.answer("❌ لغو شد.", reply_markup=pk(cb)); await cans(cb)

@dp.message(Command("start"))
async def start(m: Message, state: FSMContext):
    await state.clear()
    uid = m.from_user.id
    lang = await db.get_language(uid)
    first = not await db.welcomed(uid)
    credit = ("\n🛠 <i>ساخته‌ی @shaplier</i>" if lang == "fa" else "\n🛠 <i>Created by @shaplier</i>") if first else ""
    if first: await db.set_welcomed(uid)
    admin = await db.is_admin(uid)
    if m.chat.type != "private":
        if admin:
            text = "🔓 منوی ادمین (فقط برای خودت فعال است):" if lang == "fa" else "🔓 Admin menu (actions are tied to your account):"
            await m.answer(f"{text}{credit}", reply_markup=ikb3(await admin_menu(m))); return
        u = await db.get_user(uid)
        if u and u[5]:
            await m.answer("⛔ حساب شما مسدود است." if lang == "fa" else "⛔ Your account is blocked."); return
        c = await mycountry(uid)
        if c:
            text = f"👋 فرمانده‌ی {c}، منوی تو:" if lang == "fa" else f"👋 Commander of {c}, your menu:"
            await m.answer(f"{text}{credit}", reply_markup=ikb3(await player_menu(m))); return
        text = "🌍 خوش آمدی! برای ثبت کد، گفت‌وگوی خصوصی ربات را باز کن و /start بزن." if lang == "fa" else "🌍 Welcome! Open the bot's private chat and use /start to enter your country code."
        await m.answer(f"{text}{credit}"); return
    if admin:
        st = "🟢 روشن" if await db.get_setting("bot_active","1")=="1" else "🔴 خاموش"
        if lang == "en": st = "🟢 Online" if "روشن" in st else "🔴 Offline"
        title = "پنل فرماندهی" if lang == "fa" else "Command Panel"
        status_label = "وضعیت" if lang == "fa" else "Status"
        await m.answer(f"🔓 <b>RED DUSK — {title}</b>\n🎛 {status_label}: {st}{credit}", parse_mode="HTML", reply_markup=ikb3(await admin_menu(m))); return
    u = await db.get_user(uid)
    if u and u[5]:
        await m.answer("⛔ حساب شما مسدود شده است. با ادمین تماس بگیر." if lang == "fa" else "⛔ Your account is blocked. Contact an administrator."); return
    c = await mycountry(uid)
    if c:
        stt = await db.get_state(c)
        welcome = f"خوش برگشتی، فرمانده‌ی {c}!" if lang == "fa" else f"Welcome back, commander of {c}!"
        await m.answer(f"👋 <b>{welcome}</b>\n💰 {fmt(stt[0])}$ | 🛢 {fmt(stt[1])} | 🪨 {fmt(stt[2])} | ⚙️ {fmt(stt[3])}{credit}", parse_mode="HTML", reply_markup=ikb3(await player_menu(m))); return
    intro = "🏳 رهبری یک کشور در جنگ سرد.\n🔑 کد کشور را وارد کن." if lang == "fa" else "🏳 Lead a country through a Cold War strategy campaign.\n🔑 Enter your country code."
    await m.answer(f"🌍 <b>RED DUSK</b>\n{intro}{credit}", parse_mode="HTML", reply_markup=ikb2([("فارسی 🇮🇷","lang_fa"),("English 🇬🇧","lang_en")]))
    await state.set_state(Reg.code)

@dp.message(Reg.code)
async def reg(m: Message, state: FSMContext):
    if m.chat.type != "private":
        await state.clear()
        await m.answer("🔒 کد را فقط در گفت‌وگوی خصوصی ربات بفرست. / Send the code only in the bot's private chat.")
        return
    lang = await db.get_language(m.from_user.id)
    if not m.text:
        await m.answer("❌ لطفاً کد را به‌صورت متن بفرست." if lang == "fa" else "❌ Send the code as text.", reply_markup=ckb()); return
    t = m.text.strip()
    user = await db.get_user(m.from_user.id)
    if user and user[5]:
        await m.answer("⛔ حساب شما مسدود شده است." if lang == "fa" else "⛔ Your account is blocked.")
        return
    if ADMIN_CODE and secrets.compare_digest(t, ADMIN_CODE):
        await db.add_admin(m.from_user.id); await state.clear()
        await m.answer("✅ ادمین فعال شد." if lang == "fa" else "✅ Administrator access enabled.", reply_markup=ak(m)); return
    c = await db.register(m.from_user.id, t)
    if c == "BLOCKED":
        await m.answer("⛔ حساب شما مسدود شده است." if lang == "fa" else "⛔ Your account is blocked."); return
    if c:
        text = f"✅ ثبت‌نام: <b>{c}</b>" if lang == "fa" else f"✅ Registered: <b>{c}</b>"
        await state.clear(); await m.answer(text, parse_mode="HTML", reply_markup=ikb3(await player_menu(m)))
    else: await m.answer("❌ کد نامعتبر یا مصرف‌شده." if lang == "fa" else "❌ Invalid or already-used code.", reply_markup=ckb())


@dp.message(Command("language"))
async def language_command(m: Message):
    await m.answer("زبان را انتخاب کن / Choose a language:", reply_markup=ikb2([("فارسی 🇮🇷","lang_fa"),("English 🇬🇧","lang_en")]))


@dp.callback_query(F.data.in_({"lang_fa", "lang_en"}))
async def language_callback(cb: CallbackQuery):
    language = cb.data[5:]
    await db.set_language(cb.from_user.id, language)
    text = "✅ زبان روی فارسی تنظیم شد." if language == "fa" else "✅ Language set to English."
    menu = await admin_menu(cb) if await db.is_admin(cb.from_user.id) else await player_menu(cb)
    await cb.message.answer(text, reply_markup=ikb3(menu))
    await cans(cb)

@dp.callback_query(F.data=="pm_menu")
async def pm_menu(cb: CallbackQuery):
    await delmsg(cb); await cb.message.answer(await localized(cb,"📋 منوی تو:","📋 Your menu:"), reply_markup=ikb3(await player_menu(cb))); await cans(cb)
@dp.callback_query(F.data=="am_menu")
async def am_menu(cb: CallbackQuery):
    await delmsg(cb); await cb.message.answer(await localized(cb,"🔓 منوی ادمین:","🔓 Admin menu:"), reply_markup=ikb3(await admin_menu(cb))); await cans(cb)
@dp.callback_query(F.data=="pm_sheet")
async def pm_sheet(cb: CallbackQuery):
    c = await mycountry(cb.from_user.id)
    if not c: await cb.message.answer("/start", reply_markup=ikb3(await player_menu(cb))); await cans(cb); return
    await delmsg(cb); await safe_send(cb, await db.sheet(c, await language_of(cb)), ikb([("↩️ منو / Menu","pm_menu")]))
    await cans(cb)
@dp.callback_query(F.data=="pm_barr")
async def pm_barr(cb: CallbackQuery):
    c = await mycountry(cb.from_user.id)
    if not c: await cans(cb); return
    await delmsg(cb); await cb.message.answer(await db.barracks(c, await language_of(cb)), parse_mode="HTML", reply_markup=ikb([("↩️ منو / Menu","pm_menu")])); await cans(cb)
@dp.callback_query(F.data=="pm_build")
async def pm_build(cb: CallbackQuery):
    await delmsg(cb)
    en = await language_of(cb) == "en"
    pairs = [("🏭 Buildings" if en else "🏭 ساختمان‌ها", "bm_b"), ("⚔️ Units" if en else "⚔️ یونیت‌ها", "bm_u"), ("↩️ Menu" if en else "↩️ منو", "pm_menu")]
    await cb.message.answer("Choose an option:" if en else "انتخاب کن:", reply_markup=ikb2(pairs)); await cans(cb)
@dp.callback_query(F.data=="pm_war")
async def pm_war(cb: CallbackQuery):
    await delmsg(cb)
    en = await language_of(cb) == "en"
    pairs = [("🚀 Missile Strike" if en else "🚀 حمله موشکی", "wm_m"), ("🪖 Deployment" if en else "🪖 لشکرکشی", "wm_l"), ("↩️ Menu" if en else "↩️ منو", "pm_menu")]
    await cb.message.answer("Choose an option:" if en else "انتخاب کن:", reply_markup=ikb2(pairs)); await cans(cb)
@dp.callback_query(F.data=="pm_diplo")
async def pm_diplo(cb: CallbackQuery):
    await delmsg(cb)
    en = await language_of(cb) == "en"
    pairs = [("🤝 Trade" if en else "🤝 ترید", "dm_t"), ("📋 Pending Trades" if en else "📋 تریدهای معلق", "dm_p"), ("🛒 Market" if en else "🛒 بازار سیاه", "dm_m"), ("📢 Statement" if en else "📢 بیانیه", "dm_w"), ("🎭 Roleplay" if en else "🎭 رول/سناریو", "dm_r"), ("🏦 Bank Loan" if en else "🏦 وام بانکی", "dm_l"), ("↩️ Menu" if en else "↩️ منو", "pm_menu")]
    await cb.message.answer("Choose an option:" if en else "انتخاب کن:", reply_markup=ikb2(pairs))
    await cans(cb)
@dp.callback_query(F.data=="pm_help")
async def pm_help(cb: CallbackQuery):
    await delmsg(cb)
    if await language_of(cb) == "fa":
        pairs = [("📜 برگه","help_sheet"),("🏭 ساخت","help_build"),("⚔️ نظامی","help_war"),("🤝 دیپلماسی","help_diplo"),("🪖 پادگان","help_barracks"),("📢 بیانیه","help_tweet"),("🎭 رول","help_role"),("📜 قوانین","help_rules"),("↩️ منو","pm_menu")]
    else:
        pairs = [("📜 Sheet","help_sheet"),("🏭 Build","help_build"),("⚔️ Military","help_war"),("🤝 Diplomacy","help_diplo"),("🪖 Barracks","help_barracks"),("📢 Statement","help_tweet"),("🎭 Roleplay","help_role"),("📜 Rules","help_rules"),("↩️ Menu","pm_menu")]
    await cb.message.answer(await localized(cb,"❓ راهنما:","❓ Help:"), reply_markup=ikb2(pairs))
    await cans(cb)
@dp.callback_query(F.data=="am_game")
async def am_game(cb: CallbackQuery):
    await delmsg(cb); price = await db.get_oil_price()
    en = await language_of(cb) == "en"
    pairs = [("🔑 New Code" if en else "🔑 تولید کد","ag_c"),("📃 Active Codes" if en else "📃 کدها","ag_l"),("💰 Run Turn" if en else "💰 بازدهی","ag_y"),("🔥 Upkeep" if en else "🔥 سوخت","ag_f"),("⏯️ Toggle Access" if en else "⏯️ روشن/خاموش","ag_t"),("🛢️ Oil Price" if en else "🛢️ قیمت نفت","op_set"),("🛍 Shop" if en else "🛍 فروشگاه","shop_menu"),("↩️ Menu" if en else "↩️ منو","am_menu")]
    await cb.message.answer(f"🛢 {'Oil price' if en else 'قیمت نفت'}: {fmt(price)}$", reply_markup=ikb2(pairs))
    await cans(cb)
@dp.callback_query(F.data=="am_countries")
async def am_countries(cb: CallbackQuery):
    await delmsg(cb)
    lang = await language_of(cb)
    await cb.message.answer("Country:" if lang == "en" else "کشور:", reply_markup=ikb2([(db.country_label(c, lang), f"cs_{c}") for c in await db.all_countries()] + [("↩️ Menu" if lang == "en" else "↩️ منو","am_menu")])); await cans(cb)
@dp.callback_query(F.data=="am_events")
async def am_events(cb: CallbackQuery):
    await delmsg(cb)
    en = await language_of(cb) == "en"
    pairs = [("🎬 Media" if en else "🎬 رسانه","ev_m"),("🚫 Statement Blacklist" if en else "🚫 لیست سیاه","ev_b"),("🪖 Army Logs" if en else "🪖 لاگ ارتش‌ها","ev_a"),("↩️ Menu" if en else "↩️ منو","am_menu")]
    await cb.message.answer("Choose an option:" if en else "انتخاب کن:", reply_markup=ikb2(pairs)); await cans(cb)
@dp.callback_query(F.data=="am_econ")
async def am_econ(cb: CallbackQuery):
    await delmsg(cb)
    en = await language_of(cb) == "en"
    pairs = [("🏅 Score" if en else "🏅 امتیازدهی","ec_s"),("📊 Leaderboard" if en else "📊 جدول امتیاز","ec_b"),("📦 Trades" if en else "📦 تریدها","ec_t"),("📋 Logs" if en else "📋 مدیریت لاگ","ec_l"),("🔍 Search Logs" if en else "🔍 جستجو لاگ","ec_q"),("↩️ Menu" if en else "↩️ منو","am_menu")]
    await cb.message.answer("Choose an option:" if en else "انتخاب کن:", reply_markup=ikb2(pairs)); await cans(cb)
@dp.callback_query(F.data=="am_sec")
async def am_sec(cb: CallbackQuery):
    await delmsg(cb)
    en = await language_of(cb) == "en"
    pairs = [("🔄 Reset Country" if en else "🔄 ریست کشور","sec_rs"),("🚫 Remove Commander" if en else "🚫 اخراج پلیر","sec_kk"),("💣 Wipe Game" if en else "💣 ریست کامل","sec_wa"),("↩️ Menu" if en else "↩️ منو","am_menu")]
    await cb.message.answer("⚠️ Destructive actions:" if en else "⚠️ بخش حساس:", reply_markup=ikb2(pairs)); await cans(cb)
@dp.callback_query(F.data=="am_help")
async def am_help(cb: CallbackQuery):
    await delmsg(cb)
    if await language_of(cb) == "fa":
        pairs = [("📖 کامل ادمین","help_admin"),("🎮 مدیریت","help_game"),("📋 کشورها","help_countries"),("⚔️ رویدادها","help_events"),("📊 اقتصاد","help_econ"),("🔐 امنیت","help_security"),("↩️ منو","am_menu")]
    else:
        pairs = [("📖 Full guide","help_admin"),("🎮 Game Control","help_game"),("📋 Countries","help_countries"),("⚔️ Events","help_events"),("📊 Economy","help_econ"),("🔐 Security","help_security"),("↩️ Menu","am_menu")]
    await cb.message.answer(await localized(cb,"❓ راهنما:","❓ Help:"), reply_markup=ikb2(pairs))
    await cans(cb)


@dp.message(F.text=="پنل ادمین")
async def apanel_kb(m: Message):
    if not await db.is_admin(m.from_user.id): return
    price = await db.get_oil_price()
    st = "🟢 روشن" if await db.get_setting("bot_active","1")=="1" else "🔴 خاموش"
    await m.answer(f"🔓 <b>پنل فرماندهی RED DUSK / Command Panel</b>\n🎛 وضعیت / Status: {st}\n🛢 نفت / Oil: {fmt(price)}$", parse_mode="HTML", reply_markup=ikb3(await admin_menu(m)))

@dp.message(Command("ping"))
async def ping_cmd(m: Message):
    """تست سریع زنده بودن ربات"""
    if await db.is_admin(m.from_user.id):
        await m.answer("🏓 <b>ربات زنده است!</b>\n⚡ پاسخ در کمتر از ۱ ثانیه", parse_mode="HTML")
    else:
        await m.answer("🏓 ربات کار می‌کند!")

@dp.message(Command("help"))
@dp.message(F.text=="❓ راهنما")
async def helpm(m: Message):
    lang = await language_of(m)
    if await db.is_admin(m.from_user.id) and lang == "fa":
        pairs = [("📖 راهنمای کامل ادمین","help_admin"),("🎮 مدیریت بازی","help_game"),("📋 کشورها","help_countries"),("⚔️ رویدادها","help_events"),("📊 اقتصاد","help_econ"),("🔐 امنیت","help_security")]
    elif await db.is_admin(m.from_user.id):
        pairs = [("📖 Full admin guide","help_admin"),("🎮 Game Control","help_game"),("📋 Countries","help_countries"),("⚔️ Events","help_events"),("📊 Economy","help_econ"),("🔐 Security","help_security")]
    elif lang == "fa":
        pairs = [("📜 برگه کشور","help_sheet"),("🏭 ساخت و ارتقا","help_build"),("⚔️ اقدام نظامی","help_war"),("🤝 دیپلماسی","help_diplo"),("🪖 پادگان","help_barracks"),("📢 بیانیه","help_tweet"),("🎭 رول","help_role"),("📜 قوانین","help_rules")]
    else:
        pairs = [("📜 Country Sheet","help_sheet"),("🏭 Build","help_build"),("⚔️ Military","help_war"),("🤝 Diplomacy","help_diplo"),("🪖 Barracks","help_barracks"),("📢 Statement","help_tweet"),("🎭 Roleplay","help_role"),("📜 Rules","help_rules")]
    text = "❓ <b>راهنما</b> — روی هر بخش بزن تا ساده و کامل توضیح بدهم:" if lang == "fa" else "❓ <b>Help</b> — choose a section for a complete explanation:"
    await m.answer(text, parse_mode="HTML", reply_markup=ikb2(pairs))
@dp.message(Command("mediacheck"))
async def mediacheck_cmd(m: Message):
    if not await db.is_admin(m.from_user.id):
        await m.answer("⛔ فقط ادمین"); return
    await m.answer("🔍 در حال بررسی رسانه‌ها (ممکن است چند ثانیه طول بکشد)...")
    txt = await diagnose_media()
    for chunk in [txt[i:i+3500] for i in range(0, len(txt), 3500)]:
        await m.answer(chunk, parse_mode="HTML")

async def diagnose_media():
    lines = ["<b>🔍 وضعیت رسانه‌های ذخیره‌شده</b>", ""]
    ok = 0; bad = 0; missing = 0; bad_keys = []
    for key, label in db.MEDIA_KEYS:
        if key == "md_custom": continue
        fid = await db.get_media(key)
        if not fid:
            lines.append(f"❌ <b>{label}</b>: ذخیره نشده")
            missing += 1; continue
        try:
            f = await bot.get_file(fid)
            size_mb = (f.file_size or 0) / (1024*1024)
            lines.append(f"✅ <b>{label}</b>: سالم ({size_mb:.1f}MB)")
            ok += 1
        except Exception:
            lines.append(f"⚠️ <b>{label}</b>: <b>نامعتبر</b> — از نو آپلود کن")
            bad += 1; bad_keys.append((key, label))
    lines.append(f"\n📊 <b>جمع‌بندی:</b> ✅ {ok} سالم | ⚠️ {bad} نامعتبر | ❌ {missing} ذخیره نشده")
    if bad > 0:
        lines.append("\n💡 <b>راه‌حل:</b> از منوی «⚔️ رویدادها و رسانه → 🎬 مدیریت رسانه» ویدیوهای نامعتبر را دوباره آپلود کن.")
        for key, _label in bad_keys:
            try: await db.set_media(key, "")
            except Exception: LOGGER.exception("failed to clear invalid media key=%s", key)
        lines.append("\n🗑 file_id های نامعتبر از دیتابیس پاک شدند تا دفعه بعد خطا ندهند.")
    if missing > 0:
        lines.append("\nℹ️ رسانه‌های ذخیره‌نشده اختیاری‌اند؛ بدون آن‌ها پیام متنی ارسال می‌شود.")
    return "\n".join(lines)

@dp.callback_query(F.data.startswith("help_"))
async def help_s(cb: CallbackQuery):
    key = cb.data[5:]
    if await language_of(cb) == "en":
        txt = HELP_A_EN.get(key) or HELP_P_EN.get(key) or "—"
    else:
        txt = HELP_A.get(key) or HELP_P.get(key) or "—"
    await safe_send(cb, txt)
    await cans(cb)

@dp.message(F.text=="📜 برگه کشور")
async def psheet(m: Message):
    c = await mycountry(m.from_user.id)
    if not c: await m.answer("/start", reply_markup=pk(m)); return
    txt = await db.sheet(c, await language_of(m))
    for i in range(0, len(txt), 4000):
        await m.answer(txt[i:i+4000], reply_markup=(pk(m) if i==0 else None))

@dp.message(F.text=="🪖 پادگان")
async def pbarracks(m: Message):
    c = await mycountry(m.from_user.id)
    if not c: await m.answer("/start", reply_markup=pk(m)); return
    await m.answer(await db.barracks(c, await language_of(m)), parse_mode="HTML", reply_markup=pk(m))

@dp.message(F.text=="🏭 ساخت و ارتقا")
async def pbuild(m: Message):
    if not await mycountry(m.from_user.id): await m.answer("/start", reply_markup=pk(m)); return
    await m.answer("انتخاب کن:", reply_markup=ikb2([("🏭 ساختمان‌ها","bm_b"),("⚔️ یونیت‌ها","bm_u")]))
@dp.callback_query(F.data=="bm_b")
async def bm_b(cb: CallbackQuery):
    c = await mycountry(cb.from_user.id)
    if not c:
        await cb.answer("ابتدا /start را بزن / Use /start first", show_alert=True); return
    b = await db.get_builds(c); co = await db.get_country(c)
    await delmsg(cb)
    en = await language_of(cb) == "en"
    labels = (
        {"refinery":"Oil Refinery", "steel":"Steel Complex", "aluminum":"Aluminum Works", "engineer":"Engineering School", "aviation":"Aviation Academy", "bank":"Central Bank"}
        if en else
        {"refinery":"پالایشگاه", "steel":"فولاد", "aluminum":"آلومینیوم", "engineer":"دانشکده مهندسی", "aviation":"هوانوردی", "bank":"بانک"}
    )
    icons = {"refinery":"🏭", "steel":"🪨", "aluminum":"⚙️", "engineer":"🧑‍🔧", "aviation":"✈️", "bank":"🏦"}
    caps = {"refinery":co[3], "steel":co[4], "aluminum":co[5], "engineer":5, "aviation":5, "bank":5}
    keys = ("refinery", "steel", "aluminum", "engineer", "aviation", "bank")
    lines = [f"{icons[key]} {labels[key]}: {b.get(key, 0)}/{caps[key]}" for key in keys]
    title = "Buildings" if en else "ساختمان‌های"
    pairs = [(f"{icons[key]} {labels[key]} {b.get(key, 0)}", f"up_{key}") for key in keys]
    pairs.append(("↩️ Back" if en else "↩️ برگشت", "bk_build"))
    await cb.message.answer(f"🏭 <b>{title} {c}</b>\n" + "\n".join(lines), parse_mode="HTML", reply_markup=ikb2(pairs))
    await cans(cb)
@dp.callback_query(F.data.startswith("up_"))
async def up_do(cb: CallbackQuery):
    c = await mycountry(cb.from_user.id)
    bt = cb.data[3:]
    if not c or bt not in db.BTYPES and not (bt.startswith("cb") and bt[2:].isdigit()):
        await cb.answer("Invalid building / ساختمان نامعتبر", show_alert=True); return
    ok,msg = await db.upgrade(c, bt)
    en = await language_of(cb) == "en"
    if ok:
        lv = (await db.get_builds(c)).get(bt, 0)
        yd = await db.building_yield_desc(c, bt, lv, "en" if en else "fa")
        text = f"🎉 <b>Upgrade complete</b>\n🏭 {bt}\n📈 New level: {lv}\n💡 New yield: {html.escape(yd)}" if en else f"🎉 <b>ارتقا موفق</b>\n🏭 {html.escape(msg)}\n📈 لول جدید: {lv}\n💡 بازدهی جدید: {html.escape(yd)}"
        await cb.message.answer(text, parse_mode="HTML", reply_markup=pk(cb))
    else:
        text = "⚠️ <b>Upgrade unavailable</b>\nCheck your resources and this building's level cap." if en else f"⚠️ <b>ارتقا ناموفق</b>\n{html.escape(msg)}"
        await cb.message.answer(text, parse_mode="HTML", reply_markup=pk(cb))
    await cans(cb)
@dp.callback_query(F.data=="bm_u")
async def bm_u(cb: CallbackQuery):
    await delmsg(cb)
    en = await language_of(cb) == "en"
    labels = (("🪖 Ground", "🛡 Air Defense", "✈️ Air", "🌊 Naval", "🚀 Munitions") if en else ("🪖 زمینی", "🛡 پدافند", "✈️ هوایی", "🌊 دریایی", "🚀 موشکی"))
    await cb.message.answer("Unit category:" if en else "دسته یونیت:", reply_markup=ikb2(list(zip(labels, ("bcat_g", "bcat_d", "bcat_a", "bcat_s", "bcat_m"), strict=True))))
    await cans(cb)
@dp.callback_query(F.data.startswith("bcat_"))
async def bcat(cb: CallbackQuery):
    c = await mycountry(cb.from_user.id); cat = cb.data[5:]
    if not c or cat not in db.CATS:
        await cb.answer("دسترسی نامعتبر / Invalid request", show_alert=True); return
    all_units = await db.get_available_units_for_country(c)
    opts = [(f"{u['name']} ({fmt(u['cost_money'])}$)", f"bd_{u['name']}") for u in all_units if u["cat"]==cat]

    await delmsg(cb)
    if not opts:
        await cb.message.answer(await localized(cb, "یونیتی در این دسته نیست.", "No units are available in this category."), reply_markup=ikb([("↩️ Categories / دسته‌ها","bm_u")]))
        await cans(cb); return

    for i in range(0, len(opts), 20):
        kb = ikb(opts[i:i+20] + ([] if i+20 < len(opts) else [("↩️ Categories / دسته‌ها","bm_u")]))
        category_name = db.CAT_HEADERS_EN[cat] if await language_of(cb) == "en" else db.CATS[cat][1]
        await cb.message.answer(f"{db.CATS[cat][0]} {category_name}:", reply_markup=kb)
    await cans(cb)

@dp.callback_query(F.data.startswith("bd_"))
async def bd_do(cb: CallbackQuery):
    c = await mycountry(cb.from_user.id)
    unit_name = cb.data[3:]
    if not c:
        await cb.answer("ابتدا /start را بزن / Use /start first", show_alert=True); return
    ok, message = await db.build_unit(c, unit_name)
    if ok:
        result = f"🎉 <b>Build complete</b>\n🪖 {html.escape(unit_name)} added to your forces." if await language_of(cb) == "en" else f"🎉 <b>ساخت موفق</b>\n🪖 {html.escape(message)}"
        await cb.message.answer(result, parse_mode="HTML", reply_markup=pk(cb))
    else:
        await cb.message.answer(f"⚠️ {message}", reply_markup=pk(cb))
    await cans(cb)

@dp.callback_query(F.data=="wm_m")
async def wm_m(cb: CallbackQuery, state: FSMContext):
    c = await mycountry(cb.from_user.id)
    lang = await language_of(cb)
    others = [(db.country_label(x, lang), f"ms_{x}") for x in await db.all_countries() if x != c]
    await delmsg(cb)
    await cb.message.answer(await localized(cb, "کشور هدف:", "Target country:"), reply_markup=ikb2(others+[("↩️ Back / برگشت","bk_war")])); await cans(cb)
@dp.callback_query(F.data.startswith("ms_"))
async def ms_t(cb: CallbackQuery, state: FSMContext):
    c = await mycountry(cb.from_user.id)
    if not c:
        await cb.answer("ابتدا /start را بزن / Use /start first", show_alert=True); return
    await state.update_data(target=cb.data[3:])
    uq = await db.get_units_dict(c)
    eligible = await db.units_map(c)
    en = await language_of(cb) == "en"
    opts = [(f"{n} ({'owned' if en else 'موجودی'} {q})", f"mu_{n}") for n,q in uq.items() if q > 0 and eligible.get(n, {}).get("cat") == "m" and eligible[n].get("shot_cost", 0) > 0]
    if not opts:
        await cb.message.answer("❌ You own no usable munitions." if en else "❌ مهمات قابل شلیک نداری.", reply_markup=pk(cb)); await cans(cb); return
    await cb.message.answer("Munition:" if en else "موشک:", reply_markup=ikb2(opts)); await cans(cb)
@dp.callback_query(F.data.startswith("mu_"))
async def mu_t(cb: CallbackQuery, state: FSMContext):
    await state.update_data(unit=cb.data[3:])
    await cb.message.answer(await localized(cb, "نقطه هدف را بنویس:", "Enter the target point:"), reply_markup=ckb())
    await state.set_state(P.missile_point); await cans(cb)
@dp.message(P.missile_point)
async def mp_do(m: Message, state: FSMContext):
    point = (m.text or "").strip()
    if not point:
        await m.answer(await localized(m, "❌ نقطهٔ هدف را به‌صورت متن بنویس.", "❌ Enter a target point as text."), reply_markup=ckb()); return
    await state.update_data(point=point)
    await m.answer(await localized(m, "تعداد موشک (عدد):", "Munition count (positive integer):"), reply_markup=ckb())
    await state.set_state(P.missile_count)
@dp.message(P.missile_count)
async def mc_do(m: Message, state: FSMContext):
    d = await state.get_data()
    cnt = parse_num(m.text)
    if cnt is None or cnt <= 0: await m.answer("❌ عدد صحیح مثبت بنویس. / Enter a positive integer.", reply_markup=ckb()); return
    c = await mycountry(m.from_user.id)
    ok,msg = await db.fire_missiles(c, d["unit"], cnt, d.get("target", ""), d.get("point", ""), await language_of(m))
    if not ok: await m.answer(f"❌ {msg}", reply_markup=pk(m)); await state.clear(); return
    try:
        await db.log_event("army", f"{c} | " + (await db.barracks(c)), c)
    except Exception:
        LOGGER.exception("Could not save optional barracks snapshot after committed strike")
    await m.answer(f"✅ {msg}", reply_markup=pk(m)); await state.clear()
    later(publish_missile(c, d, cnt))

async def publish_missile(c, d, cnt):
    vid = await db.get_media(f"missile_{d['unit']}") or await db.get_media("missile_attack")
    txt = f"🚨 کشور <b>{c}</b> به سمت <b>{html.escape(str(d.get('point','')))}</b> کشور <b>{d.get('target','')}</b> تعداد <b>{cnt}</b> موشک شلیک کرد!"
    if CHANNELS.get("main"):
        ok = False
        if vid:
            try:
                await bot.send_video(CHANNELS["main"], vid, caption=txt, parse_mode="HTML"); ok = True
            except Exception:
                try: await bot.send_video(CHANNELS["main"], vid, caption=txt); ok = True
                except Exception: ok = False
        if not ok:
            try: await bot.send_message(CHANNELS["main"], txt, parse_mode="HTML")
            except Exception as e: print(f"⚠️ main: {e}")
    aids = await db.admin_ids()
    if aids: await asyncio.gather(*[notify_admin(a, f"🔔 {c} حمله موشکی به {d.get('target','')}.") for a in aids])

@dp.callback_query(F.data=="wm_l")
async def wm_l(cb: CallbackQuery, state: FSMContext):
    if cb.message.chat.type != "private":
        await cb.answer("🔒 لشکرکشی محرمانه را در گفت‌وگوی خصوصی انجام بده / Continue the secret march in private chat", show_alert=True)
        return
    await delmsg(cb)
    en = await language_of(cb) == "en"
    await cb.message.answer("Deployment type:" if en else "نوع لشکرکشی:", reply_markup=ikb3([("🌊 Sea" if en else "🌊 دریایی","mc_sea"),("🪖 Land" if en else "🪖 زمینی","mc_land"),("✈️ Air" if en else "✈️ هوایی","mc_air"),("↩️ Back" if en else "↩️ برگشت","bk_war")])); await cans(cb)
@dp.callback_query(F.data.startswith("mc_"))
async def mc_t(cb: CallbackQuery, state: FSMContext):
    if cb.message.chat.type != "private":
        await cb.answer("🔒 لشکرکشی فقط در گفت‌وگوی خصوصی / Marches require a private chat", show_alert=True)
        return
    c = await mycountry(cb.from_user.id)
    if not c:
        await cb.answer("ابتدا /start را بزن / Use /start first", show_alert=True); return
    co = await db.get_country(c)
    await state.update_data(mt=cb.data[3:], pact=co[1])
    await cb.message.answer(await localized(cb, f"پکت: <b>{co[1]}</b>\nمبدأ را بنویس:", f"Faction: <b>{co[1]}</b>\nEnter the origin:"), parse_mode="HTML", reply_markup=ckb())
    await state.set_state(P.march_src); await cans(cb)
@dp.message(P.march_src)
async def march_src(m: Message, state: FSMContext):
    value = (m.text or "").strip()
    if not value:
        await m.answer(await localized(m, "❌ مبدأ را به‌صورت متن بنویس.", "❌ Enter the origin as text."), reply_markup=ckb()); return
    await state.update_data(src=value)
    await m.answer(await localized(m, "مقصد را بنویس:", "Enter the destination:"), reply_markup=ckb()); await state.set_state(P.march_dst)
@dp.message(P.march_dst)
async def march_dst(m: Message, state: FSMContext):
    value = (m.text or "").strip()
    if not value:
        await m.answer(await localized(m, "❌ مقصد را به‌صورت متن بنویس.", "❌ Enter the destination as text."), reply_markup=ckb()); return
    await state.update_data(dst=value)
    await m.answer(await localized(m, "ساعت رسیدن (مثال 18:00):", "Arrival time (for example 18:00):"), reply_markup=ckb()); await state.set_state(P.march_hr)
@dp.message(P.march_hr)
async def march_hr(m: Message, state: FSMContext):
    value = (m.text or "").strip()
    if not value:
        await m.answer(await localized(m, "❌ ساعت رسیدن را بنویس.", "❌ Enter an arrival time."), reply_markup=ckb()); return
    await state.update_data(hr=value)
    await m.answer(await localized(m, "نیروهای اعزامی را بنویس (مثال: 2 گردان T-72B, 1000 سرباز وظیفه)\n🔒 این بخش محرمانه است و فقط ادمین می‌بیند:", "Enter the force manifest (for example: 2 T-72B battalions, 1000 conscripts).\n🔒 Only administrators can see this entry:"), reply_markup=ckb())
    await state.set_state(P.march_forces)
@dp.message(P.march_forces)
async def march_forces(m: Message, state: FSMContext):
    if m.chat.type != "private":
        await state.clear()
        await m.answer("🔒 فهرست نیروها را در گفت‌وگوی خصوصی ربات ثبت کن. / Submit the force list in private chat.")
        return
    d = await state.get_data(); c = await mycountry(m.from_user.id); mt = d.get("mt","land")
    names = {"land":"ارتش","air":"نیروی هوایی","sea":"نیروی دریایی"}
    co = await db.get_country(c)
    sk = {"ناتو":"nato","پیمان مسکو":"moscow","پیمان شانگهای":"shanghai"}.get(co[1],"nato")
    forces_txt = (m.text or "").strip()
    if not forces_txt:
        await m.answer(await localized(m, "❌ فهرست نیروها را به‌صورت متن بنویس.", "❌ Enter the force manifest as text."), reply_markup=ckb()); return
    who = f"@{m.from_user.username}" if m.from_user.username else (m.from_user.full_name or "—")
    src = html.escape(str(d.get('src',''))); dst = html.escape(str(d.get('dst',''))); hr = html.escape(str(d.get('hr','')))
    pub = f"🪖 <b>لشکرکشی {names[mt]}</b>\n{names[mt]} کشور <b>{c}</b> پکت <b>{d.get('pact','')}</b> از <b>{src}</b> به <b>{dst}</b> حرکت کرد و ساعت <b>{hr}</b> می‌رسد.\n👤 فرمانده: {html.escape(who)}"
    await db.record_march(c, mt, d.get("src", ""), d.get("dst", ""), d.get("hr", ""), forces_txt)
    await m.answer(await localized(m, "✅ لشکرکشی اعلام شد.\n🔒 نیروهای اعزامی فقط برای ادمین ثبت شد.", "✅ Deployment announced.\n🔒 The force manifest was recorded for administrators only."), reply_markup=pk(m))
    await state.clear()
    later(publish_march(c, mt, sk, names[mt], d, pub, forces_txt))

async def publish_march(c, mt, sk, name, d, pub, forces_txt):
    vid = await db.get_media(f"march_{mt}_{sk}")
    if CHANNELS.get("news"):
        ok = False
        if vid:
            try:
                await bot.send_video(CHANNELS["news"], vid, caption=pub, parse_mode="HTML"); ok = True
            except Exception:
                try:
                    await bot.send_video(CHANNELS["news"], vid, caption=pub); ok = True
                except Exception:
                    await db.clear_media(f"march_{mt}_{sk}")
                    for aid in await db.admin_ids():
                        await notify_admin(aid, f"⚠️ ویدیوی «لشکرکشی {name}» نامعتبر بود و پاک شد. از «⚔️ رویدادها → 🎬 مدیریت رسانه» دوباره آپلود کن.")
        if not ok:
            try: await bot.send_message(CHANNELS["news"], pub, parse_mode="HTML")
            except Exception:
                try: await bot.send_message(CHANNELS["news"], pub)
                except Exception as e: print(f"⚠️ news: {e}")
    aids = await db.admin_ids()
    if aids:
        await asyncio.gather(*[notify_admin(a, f"🔒 <b>لشکرکشی {c}</b> به {html.escape(str(d.get('dst', '')))}\n🪖 نیروهای اعزامی:\n{html.escape(forces_txt)}") for a in aids])

@dp.message(F.text=="🤝 دیپلماسی")
async def pdiplo(m: Message):
    if not await mycountry(m.from_user.id): await m.answer("/start", reply_markup=pk(m)); return
    await m.answer("انتخاب کن:", reply_markup=ikb2([
        ("🤝 ترید","dm_t"),("📋 تریدهای معلق","dm_p"),("🛒 بازار سیاه","dm_m"),
        ("📢 بیانیه","dm_w"),("🎭 رول/سناریو","dm_r"),("🏦 وام بانکی","dm_l")]))
@dp.callback_query(F.data=="dm_l")
async def dm_l(cb: CallbackQuery):
    ok,msg = await db.take_loan(await mycountry(cb.from_user.id))
    await cb.message.answer(("✅ " if ok else "❌ ")+await localized_db_message(cb, msg), reply_markup=pk(cb)); await cans(cb)
@dp.callback_query(F.data=="dm_w")
async def dm_w(cb: CallbackQuery, state: FSMContext):
    c = await mycountry(cb.from_user.id)
    if await db.bl_is(c): await cb.message.answer(await localized(cb, "🚫 کشورت در لیست سیاه بیانیه است.", "🚫 Your country cannot publish statements."), reply_markup=pk(cb)); await cans(cb); return
    await cb.message.answer(await localized(cb, "📢 بیانیه را بفرست.\n\n✍️ بدون عکس/ویدیو: حداکثر ۴۰۹۶ حرف\n📸 با عکس/ویدیو: حداکثر ۱۰۲۴ حرف\n\nبلندتر باشد ارسال نمی‌شود و دقیق می‌گویم چقدر جا داری.", "📢 Send your statement.\n\n✍️ Text only: up to 4,096 characters.\n📸 With a photo or video: up to 1,024 characters.\n\nIf it is too long, the bot will tell you how much room remains."), reply_markup=ckb())
    await state.set_state(P.tweet); await cans(cb)
@dp.message(P.tweet)
async def tweet_do(m: Message, state: FSMContext):
    c = await mycountry(m.from_user.id)
    if c and not await db.bl_is(c):
        co = await db.get_country(c)
        who = ("@" + m.from_user.username) if m.from_user.username else (m.from_user.full_name or "بدون یوزرنیم")
        text = (m.caption if (m.photo or m.video) else m.text) or ""
        if not text.strip() and not (m.photo or m.video):
            await m.answer(await localized(m, "❌ متن یا رسانه بفرست.", "❌ Send text or media."), reply_markup=ckb()); return
        head = f"📢 <b>بیانیه {c}</b>\n🏳 ساید: {co[1]} | 👤 {html.escape(who)}\n\n"
        has_media = bool(m.photo or m.video)
        limit = 1024 if has_media else 4096
        room = limit - len(head)
        body = html.escape(text, quote=False)
        if len(body) > room:
            await m.answer(f"❌ متن بیانیه خیلی بلند است.\n\nسقف با عکس/ویدیو: {1024 - len(head)} حرف\nسقف بدون عکس/ویدیو: {4096 - len(head)} حرف\nمتن تو: {len(text)} حرف\n\nکوتاه‌ترش کن و دوباره بفرست.", reply_markup=pk(m))
            await state.clear(); return
        await db.log_event("tweet", f"{c}: {(body or '[رسانه]')[:100]}", c)
        if CHANNELS.get("tweet"):
            await m.answer(await localized(m, "✅ بیانیه ثبت شد؛ در حال انتشار به کانال...", "✅ Statement saved; publishing to the channel..."), reply_markup=pk(m))
            asyncio.create_task(_after_tweet(m, head+body))
        else:
            await m.answer(await localized(m, "✅ بیانیه ثبت شد. کانال بیانیه تنظیم نشده است.", "✅ Statement saved. No statement channel is configured."), reply_markup=pk(m))
    await state.clear()
@dp.callback_query(F.data=="dm_r")
async def dm_r(cb: CallbackQuery, state: FSMContext):
    await delmsg(cb)
    en = await language_of(cb) == "en"
    await cb.message.answer("Type:" if en else "نوع:", reply_markup=ikb2([("Roleplay" if en else "رول","rl_role"),("Scenario" if en else "سناریو","rl_scenario")])); await state.set_state(P.add_role); await cans(cb)
@dp.callback_query(F.data.startswith("rl_"))
async def rl_pick(cb: CallbackQuery, state: FSMContext):
    await state.update_data(rkind=cb.data[3:])
    await cb.message.answer(await localized(cb, "متن کامل رول/سناریو را بنویس:", "Write the full roleplay or scenario text:"), reply_markup=ckb()); await cans(cb)
@dp.message(P.add_role)
async def role_do(m: Message, state: FSMContext):
    c = await mycountry(m.from_user.id)
    if c:
        if not (m.text or "").strip():
            await m.answer(await localized(m, "❌ متن رول یا سناریو را بفرست.", "❌ Send roleplay or scenario text."), reply_markup=ckb()); return
        d = await state.get_data(); kind = d.get("rkind","role")
        await db.add_role(c, kind, m.text)
        await db.log_event("role", f"{c} [{kind}]:\n{m.text}", c, "high")
        for aid in await db.admin_ids():
            try: await bot.send_message(aid, f"🔔 {c} یک {kind} جدید ثبت کرد. متن کامل در پنل کشور.")
            except Exception: pass
        await m.answer(await localized(m, "✅ ثبت شد؛ ادمین متن کامل را می‌خواند و امتیاز می‌دهد.", "✅ Submitted. An administrator will review the full text and assign a score."), reply_markup=pk(m))
    await state.clear()
@dp.callback_query(F.data=="dm_t")
async def dm_t(cb: CallbackQuery, state: FSMContext):
    c = await mycountry(cb.from_user.id)
    lang = await language_of(cb)
    others = [(db.country_label(x, lang), f"tr_{x}") for x in await db.all_countries() if x != c]
    await delmsg(cb)
    await cb.message.answer(await localized(cb, "با کدام کشور؟", "Trade with which country?"), reply_markup=ikb2(others)); await cans(cb)
@dp.callback_query(F.data.startswith("tr_"))
async def tr_t(cb: CallbackQuery, state: FSMContext):
    await state.update_data(tc=cb.data[3:])
    en = await language_of(cb) == "en"
    pairs = [("💰 Money" if en else "💰 پول","tfg_money"),("🛢 Oil" if en else "🛢 نفت","tfg_oil"),("🪨 Steel" if en else "🪨 فولاد","tfg_steel"),("⚙️ Aluminum" if en else "⚙️ آلومینیوم","tfg_aluminum")]
    await cb.message.answer("What will you give?" if en else "چه می‌دهی؟", reply_markup=ikb2(pairs)); await cans(cb)
@dp.callback_query(F.data.startswith("tfg_"))
async def tfg_t(cb: CallbackQuery, state: FSMContext):
    await state.update_data(fg=cb.data[4:])
    await cb.message.answer(await localized(cb, "چقدر می‌دهی؟ (عدد)", "How much will you give? (number)"), reply_markup=ckb()); await state.set_state(P.tga); await cans(cb)
@dp.message(P.tga)
async def tga_do(m: Message, state: FSMContext):
    fv = parse_float(m.text)
    if fv is None or fv <= 0: await m.answer("❌ عدد مثبت بنویس. / Enter a positive number.", reply_markup=ckb()); return
    await state.update_data(fv=fv)
    en = await language_of(m) == "en"
    pairs = [("💰 Money" if en else "💰 پول","tgr_money"),("🛢 Oil" if en else "🛢 نفت","tgr_oil"),("🪨 Steel" if en else "🪨 فولاد","tgr_steel"),("⚙️ Aluminum" if en else "⚙️ آلومینیوم","tgr_aluminum")]
    await m.answer("What will you receive?" if en else "چه می‌گیری؟", reply_markup=ikb2(pairs))
    await state.set_state(P.tgr)
@dp.callback_query(F.data.startswith("tgr_"))
async def tgr_t(cb: CallbackQuery, state: FSMContext):
    await state.update_data(tg=cb.data[4:])
    await cb.message.answer(await localized(cb, "چقدر می‌گیری؟ (عدد)", "How much will you receive? (number)"), reply_markup=ckb()); await state.set_state(P.tga2); await cans(cb)
@dp.message(P.tga2)
async def tga2_do(m: Message, state: FSMContext):
    d = await state.get_data()
    tv = parse_float(m.text)
    if tv is None or tv <= 0: await m.answer("❌ عدد مثبت بنویس. / Enter a positive number.", reply_markup=ckb()); return
    c = await mycountry(m.from_user.id)
    tid = await db.create_trade(c, d["tc"], d["fg"], d["fv"], d["tg"], tv)
    await db.log_event("trade", f"{c} به {d['tc']}: {fmt(d['fv'])} {d['fg']} در برابر {fmt(tv)} {d['tg']}", c, "high")
    await m.answer(await localized(m, f"✅ ترید #{tid} ثبت شد؛ منتظر تایید {d['tc']}.", f"✅ Trade #{tid} created. Awaiting confirmation from {d['tc']}."), reply_markup=pk(m)); await state.clear()
@dp.callback_query(F.data=="dm_p")
async def dm_p(cb: CallbackQuery):
    c = await mycountry(cb.from_user.id); trs = await db.pending_trades(c)
    await delmsg(cb)
    en = await language_of(cb) == "en"
    if not trs: await cb.message.answer("No pending trades." if en else "معلق نیست.", reply_markup=pk(cb)); await cans(cb); return
    for t in trs:
        btns = []
        if (t[1]==c and not t[7]) or (t[2]==c and not t[8]): btns.append(("✅ Confirm" if en else "✅ تایید", f"tc_{t[0]}"))
        btns.append(("❌ Cancel" if en else "❌ لغو", f"tx_{t[0]}"))
        if en:
            text = f"Trade #{t[0]}\n{db.country_label(t[1], 'en')} → {db.country_label(t[2], 'en')}\nGives {fmt(t[4])} {t[3]} | receives {fmt(t[6])} {t[5]}\nConfirmed by {db.country_label(t[1], 'en')}: {'✅' if t[7] else '❌'} | {db.country_label(t[2], 'en')}: {'✅' if t[8] else '❌'}"
        else:
            text = f"ترید #{t[0]}\n{t[1]} به {t[2]}\nمی‌دهد {fmt(t[4])} {t[3]} | می‌گیرد {fmt(t[6])} {t[5]}\nتایید {t[1]}: {'✅' if t[7] else '❌'} | تایید {t[2]}: {'✅' if t[8] else '❌'}"
        await cb.message.answer(text, reply_markup=ikb2(btns))
    await cans(cb)
@dp.callback_query(F.data.startswith("tc_"))
async def tc_do(cb: CallbackQuery):
    c = await mycountry(cb.from_user.id)
    tid = int(cb.data[3:])

    ok, msg = await db.confirm_trade(tid, c)

    if ok and "جابه‌جا شد" in msg:
        try:
            async with db._db() as dbr:
                cur = await dbr.execute("SELECT fc, tc, fg, fv, tg, tv FROM trades WHERE id=?", (tid,))
                t_data = await cur.fetchone()

            if t_data:
                fc, tc_country, fg, fv, tg_col, tv = t_data
                meta_fc = await db.get_meta(fc)
                meta_tc = await db.get_meta(tc_country)
                tg_fc = meta_fc[1]
                tg_tc = meta_tc[1]

                for recipient in {tg_fc, tg_tc} - {None}:
                    en = await db.get_language(recipient) == "en"
                    title = f"Trade #{tid} completed!" if en else f"ترید #{tid} تکمیل شد!"
                    exchange = "Exchange" if en else "تبادل"
                    result = "Resources transferred." if en else "منابع جابه‌جا شدند."
                    notice = f"✅ <b>{title}</b>\n\n🔄 {exchange}:\n{fmt(fv)} {fg} ⇄ {fmt(tv)} {tg_col}\n\n📦 {result}"
                    try: await bot.send_message(recipient, notice, parse_mode="HTML")
                    except Exception: pass

        except Exception as e:
            print(f"⚠️ Trade Notify Error: {e}")

    await cb.message.answer(("✅ " if ok else "❌ ") + await localized_db_message(cb, msg), reply_markup=pk(cb))
    await cans(cb)

@dp.callback_query(F.data.startswith("tx_"))
async def tx_do(cb: CallbackQuery):
    c = await mycountry(cb.from_user.id)
    ok = await db.cancel_trade(int(cb.data[3:]), c)
    await cb.message.answer(await localized(cb, "✅ لغو شد" if ok else "❌ لغو نشد.", "✅ Cancelled." if ok else "❌ Could not cancel this trade."), reply_markup=pk(cb)); await cans(cb)
@dp.callback_query(F.data=="dm_m")
async def dm_m(cb: CallbackQuery):
    lis = await db.list_market()
    en = await language_of(cb) == "en"
    pairs = [(f"{u} × {q} {fmt(p)}$ [{db.country_label(s, 'en') if en else s}]", f"buy_{i}") for i,s,u,q,p in lis] + [("➕ Sell equipment" if en else "➕ آگهی فروش","sell_new")]
    await delmsg(cb)
    await cb.message.answer("🛒 Market:" if en else "🛒 بازار سیاه:", reply_markup=ikb2(pairs+[("↩️ Back" if en else "↩️ برگشت","bk_diplo")])); await cans(cb)
@dp.callback_query(F.data=="sell_new")
async def sell_new(cb: CallbackQuery, state: FSMContext):
    c = await mycountry(cb.from_user.id)
    if not c:
        await cb.answer("ابتدا /start را بزن / Use /start first", show_alert=True); return
    inventory = await db.get_units_dict(c)
    opts = [(f"{name} × {quantity}", f"sl_{name}") for name, quantity in inventory.items() if quantity > 0]
    if not opts:
        await cb.message.answer(await localized(cb, "❌ تجهیزاتی برای فروش نداری.", "❌ You have no equipment to sell.")); await cans(cb); return
    for i in range(0, len(opts), 40):
        await cb.message.answer(await localized(cb, "تجهیزات:", "Equipment:"), reply_markup=ikb(opts[i:i+40]))
    await cans(cb)
@dp.callback_query(F.data.startswith("sl_"))
async def sl_t(cb: CallbackQuery, state: FSMContext):
    await state.update_data(unit=cb.data[3:])
    await cb.message.answer(await localized(cb, "تعداد و قیمت (مثال: 5 1000000):", "Quantity and price (example: 5 1000000):"), reply_markup=ckb())
    await state.set_state(P.lq); await cans(cb)
@dp.message(P.lq)
async def lq_do(m: Message, state: FSMContext):
    d = await state.get_data()
    parts = (m.text or "").split()
    if len(parts) != 2: await m.answer(await localized(m, "❌ فرمت: تعداد قیمت", "❌ Format: quantity price"), reply_markup=ckb()); return
    q = parse_num(parts[0]); p = parse_float(parts[1])
    if q is None or p is None or q <= 0 or p <= 0: await m.answer("❌ تعداد و قیمت باید مثبت باشند. / Quantity and price must be positive.", reply_markup=ckb()); return
    ok = await db.add_listing(await mycountry(m.from_user.id), d["unit"], q, p)
    await m.answer(await localized(m, "✅ آگهی ثبت شد." if ok else "❌ موجودی کافی نیست.", "✅ Listing created." if ok else "❌ Insufficient equipment."), reply_markup=pk(m)); await state.clear()
@dp.callback_query(F.data.startswith("buy_"))
async def buy_do(cb: CallbackQuery):
    r = await db.buy(await mycountry(cb.from_user.id), int(cb.data[4:]))
    result = await localized(cb, "✅ خرید شد.", "✅ Purchased.") if r is True else f"❌ {await localized_db_message(cb, r)}"
    await cb.message.answer(result, reply_markup=pk(cb)); await cans(cb)

@dp.message(F.text=="🎮 مدیریت بازی")
async def agame(m: Message):
    if not await db.is_admin(m.from_user.id): return
    price = await db.get_oil_price()
    await m.answer(f"🛢 قیمت فعلی نفت: {fmt(price)}$\nانتخاب کن:", reply_markup=ikb2([
        ("🔑 تولید کد","ag_c"),("📃 کدهای فعال","ag_l"),("💰 اعطای بازدهی","ag_y"),
        ("🔥 کسر سوخت هفتگی","ag_f"),("⏯️ روشن/خاموش","ag_t"),
        ("🛢️ تنظیم قیمت نفت","op_set"),("🛍 فروشگاه / Shop","shop_menu"),("Undo","undo_menu")]))
@dp.callback_query(F.data=="ag_c")
async def ag_c(cb: CallbackQuery):
    await delmsg(cb)
    lang = await language_of(cb)
    await cb.message.answer("Country:" if lang == "en" else "کشور:", reply_markup=ikb2([(db.country_label(c, lang), f"gc_{c}") for c in await db.all_countries()]+[("↩️ Back" if lang == "en" else "↩️ برگشت","am_game")])); await cans(cb)
@dp.callback_query(F.data.startswith("gc_"))
async def gc_do(cb: CallbackQuery):
    if cb.message.chat.type != "private":
        await cb.answer("🔒 کدها فقط در گفت‌وگوی خصوصی / Codes are private-chat only", show_alert=True)
        return
    c = cb.data[3:]; code = await db.gen_code(c)
    title = db.country_label(c, "en") if await language_of(cb) == "en" else c
    text = f"🔑 {title}: <code>{code}</code>\n\n⚠️ The previous commander was detached from this country." if await language_of(cb) == "en" else f"🔑 {title}: <code>{code}</code>\n\n⚠️ فرماندهٔ قبلی از این کشور جدا شد."
    await cb.message.answer(text, parse_mode="HTML", reply_markup=ak(cb)); await cans(cb)
@dp.callback_query(F.data=="ag_l")
async def ag_l(cb: CallbackQuery):
    if cb.message.chat.type != "private":
        await cb.answer("🔒 کدها فقط در گفت‌وگوی خصوصی / Codes are private-chat only", show_alert=True)
        return
    cs = await db.list_codes()
    en = await language_of(cb) == "en"
    txt = ("📃 Active codes:\n" if en else "📃 کدهای فعال:\n") + "\n".join(f"{db.country_label(c, 'en') if en else c}: <code>{k}</code>" for k,c in cs) if cs else ("No active codes." if en else "کدی نیست.")
    await cb.message.answer(txt, parse_mode="HTML", reply_markup=ak(cb)); await cans(cb)
@dp.callback_query(F.data=="ag_y")
async def ag_y(cb: CallbackQuery):
    cs = await db.all_countries()
    en = await language_of(cb) == "en"
    text = f"⚠️ <b>Confirm turn</b>\n🌍 Apply income, OPEC, parliament, permanent modifiers, and pilot training to {len(cs)} countries?" if en else f"⚠️ <b>تایید اعطای بازدهی</b>\n🌍 روی {len(cs)} کشور محاسبه و اعطا می‌شود: مالیات، صادرات، اوپک، پارلمان، درصدهای دائمی، تربیت خلبان.\nمطمئنی؟"
    await cb.message.answer(text, parse_mode="HTML", reply_markup=ikb2([("✅ Run turn" if en else "✅ بله، اعطا کن","agy_yes"),("❌ Cancel" if en else "❌ انصراف","cancel_op")]))
    await cans(cb)
@dp.callback_query(F.data=="agy_yes")
async def agy_yes(cb: CallbackQuery):
    res, eid = await db.apply_yield_all_with_undo(cb.from_user.id)
    tot = sum(dm for _, dm, _, _, _ in res)
    en = await language_of(cb) == "en"
    text = f"💰 <b>Turn applied</b>\n🌍 Countries: {len(res)}\n💵 Total treasury change: {tot:+,.0f}$\n🎓 Pilots trained\n🛢 OPEC, parliament, and permanent modifiers applied" if en else f"💰 <b>بازدهی نوبت اعطا شد</b>\n🌍 کشورها: {len(res)}\n💵 مجموع پول: {tot:+,.0f}$\n🎓 خلبان‌ها تربیت شدند\n🛢 اوپک و پارلمان و درصدهای دائمی اعمال شد\n⚖️ کسرهای درصدی تا فعال بودن پرچم‌ها هر نوبت تکرار می‌شوند"
    await cb.message.answer(text, parse_mode="HTML", reply_markup=ikb([("↩️ Undo this turn" if en else "↩️ برگرداندن کل این نوبت", f"undo_{eid}")]))
    await cans(cb)
@dp.callback_query(F.data=="ag_f")
async def ag_f(cb: CallbackQuery):
    en = await language_of(cb) == "en"
    text = "⚠️ <b>Confirm weekly upkeep</b>\n🛢 Deduct equipment fuel from every country's oil reserves?" if en else "⚠️ <b>تایید کسر سوخت هفتگی</b>\n🛢 سوخت نگهداری تجهیزات از نفت همه کشورها کسر می‌شود.\nمطمئنی؟"
    await cb.message.answer(text, parse_mode="HTML", reply_markup=ikb2([("✅ Deduct fuel" if en else "✅ بله، کسر کن","agf_yes"),("❌ Cancel" if en else "❌ انصراف","cancel_op")]))
    await cans(cb)
@dp.callback_query(F.data=="agf_yes")
async def agf_yes(cb: CallbackQuery):
    t = await db.upkeep_all()
    await db.log_event("upkeep", f"سوخت هفتگی کسر شد: {t:,.0f} بشکه", None)
    await cb.message.answer(await localized(cb, f"🔥 <b>سوخت هفتگی کسر شد</b>\n🛢 مجموع: {fmt(t)} بشکه از مخازن کشورها", f"🔥 <b>Weekly fuel deducted</b>\n🛢 Total: {fmt(t)} barrels"), parse_mode="HTML", reply_markup=ak(cb))
    await cans(cb)
@dp.callback_query(F.data=="ag_t")
async def ag_t(cb: CallbackQuery):
    nv = "0" if await db.get_setting("bot_active","1")=="1" else "1"
    await db.set_setting("bot_active", nv)
    text = await localized(cb, f"{'🟢 روشن' if nv=='1' else '🔴 خاموش'}\nوقتی خاموش است فقط ادمین کنترل کامل دارد.", f"{'🟢 Online' if nv=='1' else '🔴 Paused'}\nWhile paused, only administrators can use the bot.")
    await cb.message.answer(text, reply_markup=ak(cb)); await cans(cb)
@dp.callback_query(F.data=="op_set")
async def op_set(cb: CallbackQuery, state: FSMContext):
    price = await db.get_oil_price()
    await cb.message.answer(await localized(cb, f"🛢 قیمت فعلی نفت: {fmt(price)}$\nقیمت جدید را وارد کن (عدد):", f"🛢 Current oil price: ${fmt(price)}\nEnter the new price (number):"), reply_markup=ckb())
    await state.set_state(A.opec_price); await cans(cb)
@dp.message(A.opec_price)
async def op_price(m: Message, state: FSMContext):
    price = parse_float(m.text)
    if price is None or price < 0: await m.answer("❌ قیمت باید عدد نامنفی باشد. / Enter a nonnegative price.", reply_markup=ckb()); return
    oldp = await db.get_oil_price()
    await db.set_oil_price(price)
    await db.log_event("opec", f"قیمت نفت به {fmt(price)} دلار تغییر کرد", None, "high")
    eid = await db.push_undo(m.from_user.id, "قیمت نفت", "oil", old=oldp)
    en = await language_of(m) == "en"
    await m.answer(f"✅ Oil price changed to ${fmt(price)}." if en else f"✅ قیمت نفت به {fmt(price)}$ تغییر کرد.", reply_markup=ikb([(f"↩️ Restore ${fmt(oldp)}" if en else f"↩️ برگردان به {fmt(oldp)}$", f"undo_{eid}")]))
    await state.clear()


@dp.callback_query(F.data == "shop_menu")
async def shop_menu(cb: CallbackQuery):
    items = await db.list_custom_units()
    summary = (
        f"🛍 فروشگاه / Shop\n{len(items)} آیتم / items\n"
        "آیتم جدید به صورت پیش‌فرض برای هیچ کشوری فعال نیست. / New items start inactive."
    )
    await cb.message.answer(
        summary,
        reply_markup=ikb2([
            ("➕ آیتم جدید / Add item", "sha_new"),
            ("🌍 فعال‌سازی کشور / Country activation", "shop_countries"),
            ("↩️ برگشت / Back", "am_game"),
        ]),
    )
    await cans(cb)


@dp.callback_query(F.data == "sha_new")
async def shop_new(cb: CallbackQuery, state: FSMContext):
    await cb.message.answer(
        "🛍 یک خط با ۱۰ بخش جداشده با | بفرست:\n"
        "نام | کشور یا NATO General/Moscow Pact General/Shanghai Pact General | "
        "دسته g/d/a/s/m | قیمت دلار | فولاد | آلومینیوم | تعداد بسته | "
        "سوخت هفتگی | هزینه هر شلیک (برای m) | توضیح\n\n"
        "Send one line with 10 pipe-separated fields:\n"
        "name | country or faction scope | category | money | steel | aluminum | "
        "batch quantity | weekly fuel | shot cost (m only) | description\n"
        "Example: Test Rover | ایران | g | 100000 | 2 | 0 | 1 | 0 | 0 | Test ground vehicle",
        reply_markup=ckb(),
    )
    await state.set_state(A.shop_item)
    await cans(cb)


@dp.message(A.shop_item)
async def shop_save(m: Message, state: FSMContext):
    fields = [part.strip() for part in (m.text or "").split("|")]
    if len(fields) != 10:
        await m.answer("❌ دقیقاً ۱۰ بخش لازم است. / Exactly 10 fields are required.", reply_markup=ckb())
        return
    name, scope, category, money_text, steel_text, aluminum_text, batch_text, weekly_text, shot_text, description = fields
    allowed_scopes = set(await db.all_countries()) | set(db.SIDE_GENERIC.values())
    money, steel, aluminum, weekly, shot_cost = [
        parse_float(value)
        for value in (money_text, steel_text, aluminum_text, weekly_text, shot_text)
    ]
    batch = parse_num(batch_text)
    if (
        not name or len(name.encode("utf-8")) > 45 or "<" in name or ">" in name
        or not description or scope not in allowed_scopes or category not in db.CATS
        or batch is None or batch <= 0
        or any(value is None or value < 0 for value in (money, steel, aluminum, weekly, shot_cost))
        or (category == "m" and shot_cost <= 0)
    ):
        await m.answer("❌ نام، دامنه، دسته یا مقدارها نامعتبرند. / Invalid name, scope, category, or values.", reply_markup=ckb())
        return
    if name in db.UNITS or any(item[0] == name for item in await db.list_custom_units()):
        await m.answer("❌ این نام قبلاً وجود دارد. / This name already exists.", reply_markup=ckb())
        return
    values = (name, scope, money, steel, aluminum, 0, weekly, batch, 0, 0, category, "", description, shot_cost)
    try:
        await db.add_custom_unit(values)
    except (ValueError, sqlite3.IntegrityError):
        await m.answer("❌ آیتم نامعتبر است یا نامش قبلاً ثبت شده. / Invalid item or duplicate name.", reply_markup=ckb())
        return
    await state.clear()
    await m.answer(
        f"✅ {html.escape(name)} ذخیره شد و هنوز غیرفعال است. / Saved and inactive.\n"
        "برای فعال‌سازی، فروشگاه ← کشور را انتخاب کن. / Activate it from Shop → Country.",
        parse_mode="HTML",
        reply_markup=ikb([("🛍 فروشگاه / Shop", "shop_menu")]),
    )


@dp.callback_query(F.data == "shop_countries")
async def shop_countries(cb: CallbackQuery):
    countries = await db.all_countries()
    pairs = [(country, f"shopc_{index}") for index, country in enumerate(countries)]
    await cb.message.answer("🌍 کشور / Country:", reply_markup=ikb2(pairs))
    await cans(cb)


@dp.callback_query(F.data.startswith("shopc_"))
async def shop_country(cb: CallbackQuery):
    try:
        index = int(cb.data[6:])
        country = (await db.all_countries())[index]
    except (ValueError, IndexError):
        await cb.answer("کشور نامعتبر / Invalid country", show_alert=True)
        return
    items = await db.shop_items_for_country(country)
    if not items:
        await cb.message.answer("آیتمی برای این کشور نیست. / No items for this country.")
        await cans(cb)
        return
    pairs = [
        (f"{'✅' if item[8] else '⚪'} {item[0]} [{item[2]}]", f"sht_{index}_{item_index}")
        for item_index, item in enumerate(items)
    ]
    for offset in range(0, len(pairs), 20):
        await cb.message.answer(
            f"🛍 {country} — انتخاب برای تغییر وضعیت / Tap to toggle:",
            reply_markup=ikb(pairs[offset:offset + 20]),
        )
    await cans(cb)


@dp.callback_query(F.data.startswith("sht_"))
async def shop_toggle(cb: CallbackQuery):
    try:
        country_index, item_index = (int(part) for part in cb.data[4:].split("_", 1))
        country = (await db.all_countries())[country_index]
        item = (await db.shop_items_for_country(country))[item_index]
    except (ValueError, IndexError):
        await cb.answer("آیتم نامعتبر / Invalid item", show_alert=True)
        return
    name, old_active = item[0], bool(item[8])
    if not await db.set_shop_item_active(country, name, not old_active):
        await cb.answer("آیتم یافت نشد / Item not found", show_alert=True)
        return
    undo_id = await db.push_undo(
        cb.from_user.id,
        f"فروشگاه / Shop {country}: {name}",
        "shop_active",
        country=country,
        unit=name,
        old=old_active,
    )
    status = "فعال / Active" if not old_active else "غیرفعال / Inactive"
    await cb.message.answer(
        f"🛍 {html.escape(name)} — {status}",
        parse_mode="HTML",
        reply_markup=ikb([("↩️ بازگردانی / Undo", f"undo_{undo_id}")]),
    )
    await cans(cb)

@dp.message(F.text=="📋 کشورها")
async def acountries(m: Message):
    if not await db.is_admin(m.from_user.id): return
    await m.answer("کشور:", reply_markup=ikb2([(c, f"cs_{c}") for c in await db.all_countries()]))
@dp.callback_query(F.data.startswith("cs_"))
async def cs_menu(cb: CallbackQuery):
    c = cb.data[3:]
    ps = await db.get_parliament_state(c)
    await delmsg(cb)
    en = await language_of(cb) == "en"
    labels = (
        ("📜 Sheet", "✏️ Resources", "⚖️ Sanctions / War", "👤 President", "👥 Barracks", "🎯 Equipment", "🏅 Score", "📈 Turn Preview", "📊 Modifiers", "📝 Info", "🏭 Building Levels", "🔧 Upgrade Caps", "🔁 Faction", "➕ Production", "🎭 Roleplay", "🏛 Parliament", "🔄 Reset", "🚫 Kick")
        if en else
        ("📜 برگه", "✏️ منابع", "⚖️ تحریم/جنگ", "👤 رئیس جمهور", "👥 پادگان", "🎯 تجهیزات", "🏅 امتیازدهی", "📈 پیش‌نمایش بازدهی", "📊 درصدهای دائمی", "📝 اینفو", "🏭 لول ساختمان", "🔧 سقف ارتقا", "🔁 ساید", "➕ تولیدی", "🎭 رول‌ها", "🏛 پارلمان", "🔄 ریست", "🚫 اخراج")
    )
    callbacks = ("sh", "ed", "fl", "pr", "pe", "uq", "sc", "py", "mdf", "inf", "blv", "cap", "sd", "ab", "crl", "pp", "rs", "kk")
    pairs = list(zip(labels, (f"{prefix}_{c}" for prefix in callbacks), strict=True))
    title = db.country_label(c, "en") if en else c
    status = (ps or "Normal") if en else (ps or "عادی")
    parliament = "Parliament" if en else "پارلمان"
    await cb.message.answer(f"📋 <b>{title}</b>\n🏛 {parliament}: {status}", parse_mode="HTML", reply_markup=ikb2(pairs))
    await cans(cb)
@dp.callback_query(F.data.startswith("py_"))
async def py_t(cb: CallbackQuery):
    c = cb.data[3:]
    await delmsg(cb)
    await safe_send(cb, await db.preview_yield(c, await language_of(cb)), ikb([(await localized(cb, "↩️ برگشت", "↩️ Back"), f"cs_{c}")]))
    await cans(cb)

@dp.callback_query(F.data.startswith("sh_"))
async def sh_do(cb: CallbackQuery):
    await cans(cb)
    await safe_send(cb, await db.sheet(cb.data[3:], await language_of(cb)), ak(cb))
@dp.callback_query(F.data.startswith("ed_"))
async def ed_t(cb: CallbackQuery):
    c = cb.data[3:]
    await delmsg(cb)
    en = await language_of(cb) == "en"
    labels = ("💰 Money", "🛢 Oil", "🪨 Steel", "⚙️ Aluminum", "📊 Tax income", "💸 Export income", "😃 Satisfaction", "↩️ Back") if en else ("💰 پول", "🛢 نفت", "🪨 فولاد", "⚙️ آلومینیوم", "📊 مالیات", "💸 صادرات", "😃 رضایت", "↩️ برگشت")
    fields = ("money", "oil", "steel", "aluminum", "tax_income", "export_income", "satisfaction")
    pairs = [(label, f"edr_{c}_{field}") for label, field in zip(labels[:-1], fields, strict=True)]
    pairs.append((labels[-1], f"cs_{c}"))
    title = db.country_label(c, "en") if en else c
    await cb.message.answer(f"✏️ {title} — {'which resource?' if en else 'کدام منبع؟'}", reply_markup=ikb2(pairs))
    await cans(cb)
@dp.callback_query(F.data.startswith("edr_"))
async def edr_t(cb: CallbackQuery, state: FSMContext):
    _, c, f = cb.data.split("_", 2)
    await state.update_data(ec=c, ef=f)
    title = f"New {f} value for {db.country_label(c, 'en')}:\n\n• Plain number: replace\n• Plus (+): add\n• Minus (-): subtract\n• Percent (%): adjust by this share of the current value\n\nExample: 50000, +10000, -5000, or +10%" if await language_of(cb) == "en" else f"مقدار جدید {f} برای {c}:\n\n• عدد ساده: جایگزین می‌شود\n• با مثبت (+): اضافه می‌شود\n• با منفی (-): کم می‌شود\n• با درصد (%): همان درصد از مقدار فعلی اضافه یا کم می‌شود\n\nمثال: 50000 یا +10000 یا -5000 یا +10%"
    await cb.message.answer(title, reply_markup=ckb())
    await state.set_state(A.eval_); await cans(cb)
@dp.message(A.eval_)
async def eval_do(m: Message, state: FSMContext):
    d = await state.get_data()
    v, mode = parse_signed(m.text)
    if v is None: await m.answer(await localized(m, "❌ عدد معتبر بنویس.", "❌ Enter a valid number."), reply_markup=ckb()); return
    st = await db.get_state(d["ec"])
    idx = {"money":0,"oil":1,"steel":2,"aluminum":3,"tax_income":4,"export_income":5,"satisfaction":6}[d["ef"]]
    cur = st[idx]
    if mode == "abs":
        await db.set_res(d["ec"], d["ef"], v); new = v
        msg = f"🎉 <b>Updated</b>\n✏️ {d['ef']} in {db.country_label(d['ec'], 'en')} = {fmt(new)}" if await language_of(m) == "en" else f"🎉 <b>تنظیم موفق</b>\n✏️ {d['ef']} در {d['ec']} = {fmt(new)}"
    else:
        delta = v if mode == "rel" else cur * v / 100.0
        await db.adjust_res(d["ec"], d["ef"], delta)
        new = cur + delta
        msg = f"🎉 <b>Updated</b>\n{'➕' if delta >= 0 else '➖'} Change: {delta:+,.0f}\n✏️ New {d['ef']}: {fmt(new)}" if await language_of(m) == "en" else f"🎉 <b>اعمال موفق</b>\n{'➕' if delta >= 0 else '➖'} تغییر: {delta:+,.0f}\n✏️ مقدار جدید {d['ef']}: {fmt(new)}"
    eid = await db.push_undo(m.from_user.id, f"منابع {d['ec']}: {d['ef']}", "res", c=d["ec"], f=d["ef"], old=cur)
    undo = f"↩️ Restore {d['ef']} to {fmt(cur)}" if await language_of(m) == "en" else f"↩️ برگردان: {d['ef']} به {fmt(cur)}"
    await m.answer(msg, parse_mode="HTML", reply_markup=ikb([(undo, f"undo_{eid}")]))
    await state.clear()
@dp.callback_query(F.data.startswith("fl_"))
async def fl_t(cb: CallbackQuery):
    c = cb.data[3:]; st = await db.get_state(c)
    en = await language_of(cb) == "en"
    if en:
        txt = (f"⚖️ <b>Status of {db.country_label(c, 'en')}</b>\n\n"
               f"🚫 <b>Sanctions:</b> {'On 🔴' if st[7] else 'Off 🟢'}\n"
               "When on, exports stop unless a level-3 bank preserves 20%.\n\n"
               f"⚔️ <b>War:</b> {'On 🔴' if st[8] else 'Off 🟢'}\n"
               "When on, exports fall by 25%, level-4 bank interest stops, and military action against this country is allowed.\n")
    else:
        txt = (f"⚖️ <b>وضعیت {c}</b>\n\n🚫 <b>تحریم:</b> {'فعال 🔴' if st[7] else 'غیرفعال 🟢'}\n"
               "فعال: صادرات صفر، مگر بانک لول 3 که بیست درصد را نگه می‌دارد.\n\n"
               f"⚔️ <b>جنگ:</b> {'فعال 🔴' if st[8] else 'غیرفعال 🟢'}\n"
               "فعال: صادرات 25 درصد کمتر، سود بانک لول 4 قطع، اقدام نظامی روی این کشور مجاز.\n")
    await cb.message.answer(txt, parse_mode="HTML", reply_markup=ikb2([
        (f"🚫 Sanctions (now: {'on' if st[7] else 'off'})" if en else f"🚫 تحریم (الان: {'بله' if st[7] else 'خیر'})", f"fls_{c}"),
        (f"⚔️ War (now: {'on' if st[8] else 'off'})" if en else f"⚔️ جنگ (الان: {'بله' if st[8] else 'خیر'})", f"flw_{c}"),
        ("↩️ Back" if en else "↩️ برگشت", f"cs_{c}")]))
    await cans(cb)
@dp.callback_query(F.data.startswith("fls_"))
async def fls_do(cb: CallbackQuery):
    c = cb.data[4:]; nv = await db.toggle_flag(c, "sanctioned")
    eid = await db.push_undo(cb.from_user.id, f"تحریم {c}", "flag_toggle", c=c, f="sanctioned")
    en = await language_of(cb) == "en"
    text = f"✅ Sanctions: {'on' if nv else 'off'}" if en else f"✅ تحریم: {'بله' if nv else 'خیر'}"
    await cb.message.answer(text, reply_markup=ikb([("↩️ Undo sanctions" if en else "↩️ برگردان تحریم", f"undo_{eid}")]))
    await cans(cb)
@dp.callback_query(F.data.startswith("flw_"))
async def flw_do(cb: CallbackQuery):
    c = cb.data[4:]; nv = await db.toggle_flag(c, "war")
    eid = await db.push_undo(cb.from_user.id, f"جنگ {c}", "flag_toggle", c=c, f="war")
    en = await language_of(cb) == "en"
    text = f"✅ War: {'on' if nv else 'off'}" if en else f"✅ جنگ: {'بله' if nv else 'خیر'}"
    await cb.message.answer(text, reply_markup=ikb([("↩️ Undo war" if en else "↩️ برگردان جنگ", f"undo_{eid}")]))
    await cans(cb)
@dp.callback_query(F.data.startswith("pr_"))
async def pr_t(cb: CallbackQuery, state: FSMContext):
    await state.update_data(pc=cb.data[3:])
    await cb.message.answer(await localized(cb, "نام رئیس جمهور:", "President's name:"), reply_markup=ckb())
    await state.set_state(A.pr); await cans(cb)
@dp.message(A.pr)
async def pr_do(m: Message, state: FSMContext):
    d = await state.get_data()
    if not m.text or not m.text.strip() or len(m.text) > 100:
        await m.answer(await localized(m, "❌ نام معتبر بنویس (حداکثر ۱۰۰ نویسه).", "❌ Enter a valid name (up to 100 characters)."), reply_markup=ckb())
        return
    oldp = (await db.get_meta(d["pc"]))[0]
    await db.set_president(d["pc"], m.text.strip())
    eid = await db.push_undo(m.from_user.id, f"رئیس جمهور {d['pc']}", "president", c=d["pc"], old=oldp)
    en = await language_of(m) == "en"
    undo = f"↩️ Restore: {oldp or '—'}" if en else f"↩️ برگردان: {oldp or '—'}"
    await m.answer("✅ Saved." if en else "✅ ثبت شد.", reply_markup=ikb([(undo, f"undo_{eid}")]))
    await state.clear()
@dp.callback_query(F.data.startswith("pe_"))
async def pe_t(cb: CallbackQuery, state: FSMContext):
    c = cb.data[3:]
    await state.update_data(pec=c)
    await delmsg(cb)
    en = await language_of(cb) == "en"
    btns = [(db.PERSONNEL_EN[x] if en else x, f"pec_{i}_{c}") for i,x in enumerate(db.PERSONNEL_CATS)]
    btns += [(f"✈️ Pilot level {lv}" if en else f"✈️ خلبان لول {lv}", f"ppl_{lv}_{c}") for lv in range(1,6)]
    btns.append(("↩️ Back" if en else "↩️ برگشت", f"cs_{c}"))
    title = db.country_label(c, "en") if en else c
    await cb.message.answer(f"👥 {'Barracks' if en else 'پادگان'} {title} — {'what would you edit?' if en else 'کدام را تنظیم کنم؟'}", reply_markup=ikb2(btns)); await cans(cb)
@dp.callback_query(F.data.startswith("pec_"))
async def pec_t(cb: CallbackQuery, state: FSMContext):
    _, idx, c = cb.data.split("_", 2)
    category = db.PERSONNEL_CATS[int(idx)]
    await state.update_data(cat=category, pec=c)
    en = await language_of(cb) == "en"
    label = db.PERSONNEL_EN[category] if en else category
    guide = "Plain number: replace | plus: add | minus: subtract | percent: change by that share of current value\nExample: 240000, +1000, -500, or +10%" if en else "عدد ساده: جایگزین | با مثبت: اضافه | با منفی: کم | با درصد: همان درصد از مقدار فعلی\nمثال: 240000 یا +1000 یا -500 یا +10%"
    await cb.message.answer(f"👥 <b>{label}</b> — {db.country_label(c, 'en') if en else c}\n\n{guide}", parse_mode="HTML", reply_markup=ckb())
    await state.set_state(A.pe); await cans(cb)
@dp.callback_query(F.data.startswith("ppl_"))
async def ppl_t(cb: CallbackQuery, state: FSMContext):
    _, lv, c = cb.data.split("_", 2)
    await state.update_data(cat=f"__pilot_{lv}", pec=c)
    en = await language_of(cb) == "en"
    guide = "Plain number: replace | plus: add | minus: subtract | percent: change by that share of current value" if en else "عدد ساده: جایگزین | با مثبت: اضافه | با منفی: کم | با درصد: همان درصد از مقدار فعلی"
    await cb.message.answer(f"✈️ <b>{'Pilot level' if en else 'خلبان لول'} {lv}</b> — {db.country_label(c, 'en') if en else c}\n\n{guide}", parse_mode="HTML", reply_markup=ckb())
    await state.set_state(A.pe); await cans(cb)
@dp.message(A.pe)
async def pe_do(m: Message, state: FSMContext):
    d = await state.get_data()
    c = d.get("pec"); cat = d.get("cat")
    if not c or not cat:
        await m.answer(await localized(m, "❌ ابتدا از منوی کشورها، 👥 پادگان، کشور را انتخاب کن.", "❌ Choose a country from Countries → Barracks first."), reply_markup=ak(m)); await state.clear(); return
    v, mode = parse_signed(m.text)
    if v is None: await m.answer(await localized(m, "❌ عدد معتبر بنویس.", "❌ Enter a valid number."), reply_markup=ckb()); return
    en = await language_of(m) == "en"
    if cat.startswith("__pilot_"):
        lv = int(cat.replace("__pilot_",""))
        cur = (await db.get_pilots(c)).get(lv, 0)
        if mode == "abs": new = int(v); await db.set_pilots(c, lv, new); delta = new - cur
        else:
            delta = int(v) if mode == "rel" else int(cur * v / 100.0)
            new = await db.adjust_pilots(c, lv, delta)
            delta = new - cur
        eid = await db.push_undo(m.from_user.id, f"خلبان لول {lv} {c}", "pilots", c=c, lv=lv, old=cur)
        label = f"Pilot level {lv}" if en else f"خلبان لول {lv}"
        text = f"🎉 <b>{label}</b> — {db.country_label(c, 'en') if en else c}\n{'➕' if delta>=0 else '➖'} {'Change' if en else 'تغییر'}: {delta:+,}\n👥 {'New total' if en else 'مقدار جدید'}: <b>{new:,}</b>"
        await m.answer(text, parse_mode="HTML", reply_markup=ikb([(f"↩️ Restore to {cur:,}" if en else f"↩️ برگردان به {cur:,}", f"undo_{eid}")]))
    else:
        cur = (await db.get_personnel(c)).get(cat, 0)
        if mode == "abs": new = int(v); await db.set_personnel(c, cat, new); delta = new - cur
        else:
            delta = int(v) if mode == "rel" else int(cur * v / 100.0)
            new = await db.adjust_personnel(c, cat, delta)
            delta = new - cur
        eid = await db.push_undo(m.from_user.id, f"{cat} {c}", "personnel", c=c, cat=cat, old=cur)
        label = db.PERSONNEL_EN[cat] if en else cat
        text = f"🎉 <b>{label}</b> — {db.country_label(c, 'en') if en else c}\n{'➕' if delta>=0 else '➖'} {'Change' if en else 'تغییر'}: {delta:+,}\n👥 {'New total' if en else 'مقدار جدید'}: <b>{new:,}</b>"
        await m.answer(text, parse_mode="HTML", reply_markup=ikb([(f"↩️ Restore to {cur:,}" if en else f"↩️ برگردان به {cur:,}", f"undo_{eid}")]))
    await state.clear()
@dp.callback_query(F.data.startswith("uq_"))
async def uq_t(cb: CallbackQuery):
    c = cb.data[3:]
    await delmsg(cb)
    en = await language_of(cb) == "en"
    labels = ("🪖 Ground", "🛡 Air defense", "✈️ Air", "🌊 Naval", "🚀 Munitions") if en else ("🪖 زمینی", "🛡 پدافند", "✈️ هوایی", "🌊 دریایی", "🚀 موشکی")
    pairs = [(label, f"uqc_{c}_{cat}") for label, cat in zip(labels, ("g", "d", "a", "s", "m"), strict=True)]
    pairs.append(("↩️ Back" if en else "↩️ برگشت", f"cs_{c}"))
    await cb.message.answer(f"🎯 {'Equipment' if en else 'تجهیزات'} {db.country_label(c, 'en') if en else c} — {'which category?' if en else 'کدام دسته؟'}", reply_markup=ikb2(pairs))
    await cans(cb)
@dp.callback_query(F.data.startswith("uqc_"))
async def uqc_t(cb: CallbackQuery, state: FSMContext):
    _, c, cat = cb.data.split("_", 2)
    if cat not in db.CATS:
        await cb.answer("Invalid category / دسته نامعتبر", show_alert=True); return
    um = await db.units_map(c)
    names = [nn for nn,v in um.items() if v["cat"]==cat]
    uq = await db.get_units_dict(c)
    await state.update_data(uq_c=c, uq_list=names)
    await delmsg(cb)
    opts = [(f"{nn}: {uq.get(nn,0):,}", f"uqu_{i}") for i,nn in enumerate(names)]
    en = await language_of(cb) == "en"
    opts.append(("↩️ Categories" if en else "↩️ دسته‌ها", f"uq_{c}"))
    for i in range(0, len(opts), 40):
        label = db.CAT_HEADERS_EN[cat] if en else db.CATS[cat][1]
        await cb.message.answer(f"🎯 {label} — {'select equipment to change its quantity:' if en else 'بزن تا تعدادش را عوض کنی:'}", reply_markup=ikb(opts[i:i+40]))
    await cans(cb)
@dp.callback_query(F.data.startswith("uqu_"))
async def uqu_t(cb: CallbackQuery, state: FSMContext):
    d = await state.get_data()
    i = int(cb.data[4:]); names = d.get("uq_list", []); c = d.get("uq_c","")
    if i >= len(names): await cans(cb); return
    await state.update_data(uq_name=names[i])
    q = await db.get_unit_qty(c, names[i])
    en = await language_of(cb) == "en"
    guide = "Plain number: replace | plus: add | minus: subtract | percent: change by that share of current quantity\nExample: +5, -2, 10, or +20%" if en else "عدد ساده: جایگزین | با مثبت: اضافه | با منفی: کم | با درصد: همان درصد از موجودی فعلی\nمثال: +5 یا -2 یا 10 یا +20%"
    await cb.message.answer(f"🎯 <b>{html.escape(names[i])}</b> — {'Current quantity' if en else 'موجودی فعلی'}: {q:,}\n\n{guide}", parse_mode="HTML", reply_markup=ckb())
    await state.set_state(A.ue_state); await cans(cb)
@dp.message(A.ue_state)
async def ue_save(m: Message, state: FSMContext):
    d = await state.get_data()
    c = d.get("uq_c",""); name = d.get("uq_name","")
    if not c or not name:
        await m.answer(await localized(m, "❌ ابتدا از منوی کشور → 🎯 تجهیزات، یونیت را انتخاب کن.", "❌ Select equipment from the country menu first."), reply_markup=ak(m)); await state.clear(); return
    v, mode = parse_signed(m.text)
    if v is None: await m.answer(await localized(m, "❌ عدد معتبر بنویس.", "❌ Enter a valid number."), reply_markup=ckb()); return
    cur = await db.get_unit_qty(c, name)
    if mode == "abs": new = int(v); delta = new - cur
    else:
        delta = int(v) if mode == "rel" else int(cur * v / 100.0)
        new = max(0, cur + delta)
        delta = new - cur
    await db.set_units(c, name, new)
    await db.log_event("units", f"{c}: {name} تغییر {delta:+,} | موجودی {new:,}", c)
    eid = await db.push_undo(m.from_user.id, f"{name} {c}", "units", c=c, unit=name, old=cur)
    en = await language_of(m) == "en"
    text = f"🎉 <b>{html.escape(name)}</b> — {db.country_label(c, 'en') if en else c}\n{'➕' if delta>=0 else '➖'} {'Change' if en else 'تغییر'}: {delta:+,}\n📦 {'New quantity' if en else 'موجودی جدید'}: <b>{new:,}</b>"
    await m.answer(text, parse_mode="HTML", reply_markup=ikb([(f"↩️ Restore to {cur:,}" if en else f"↩️ برگردان به {cur:,}", f"undo_{eid}")]))
    await state.clear()
@dp.callback_query(F.data.startswith("inf_"))
async def inf_t(cb: CallbackQuery, state: FSMContext):
    await state.update_data(ic=cb.data[4:])
    await cb.message.answer(await localized(cb, "متن اینفو:", "Country information text:"), reply_markup=ckb())
    await state.set_state(A.inf); await cans(cb)
@dp.message(A.inf)
async def inf_do(m: Message, state: FSMContext):
    d = await state.get_data()
    if m.text is None or len(m.text) > 2000:
        await m.answer(await localized(m, "❌ متن معتبر بفرست (حداکثر ۲۰۰۰ نویسه).", "❌ Send text up to 2,000 characters."), reply_markup=ckb())
        return
    oldi = (await db.get_country(d["ic"]))[11]
    await db.set_info(d["ic"], m.text.strip())
    eid = await db.push_undo(m.from_user.id, f"اینفو {d['ic']}", "info", c=d["ic"], old=oldi)
    en = await language_of(m) == "en"
    await m.answer("✅ Saved." if en else "✅ ثبت شد.", reply_markup=ikb([("↩️ Restore information" if en else "↩️ برگردان اینفو", f"undo_{eid}")]))
    await state.clear()
@dp.callback_query(F.data.startswith("blv_"))
async def blv_t(cb: CallbackQuery):
    c = cb.data[4:]; b = await db.get_builds(c); co = await db.get_country(c)
    en = await language_of(cb) == "en"
    opts = []
    names = {"refinery":"Oil refinery", "steel":"Steel complex", "aluminum":"Aluminum works", "engineer":"Engineering school", "aviation":"Aviation academy", "bank":"Central bank"}
    for bt in ("refinery","steel","aluminum","engineer","aviation","bank"):
        mx = {"refinery":co[3],"steel":co[4],"aluminum":co[5],"engineer":5,"aviation":5,"bank":5}[bt]
        opts.append((f"{names[bt] if en else bt}: {b.get(bt,0)}/{mx}", f"blvb_{c}_{bt}"))
    for bid,name,restype,per,cost,steel,maxlv in await db.get_custom_builds(c):
        opts.append((f"{name}: {b.get('cb'+str(bid),0)}/{maxlv}", f"blvb_{c}_cb{bid}"))
    opts.append(("↩️ Back" if en else "↩️ برگشت", f"cs_{c}"))
    await delmsg(cb)
    title = db.country_label(c, "en") if en else c
    await cb.message.answer(f"🏭 <b>{'Building levels' if en else 'لول ساختمان‌های'} {title}</b> — {'select a building:' if en else 'کدام را تغییر دهم؟'}", parse_mode="HTML", reply_markup=ikb2(opts)); await cans(cb)
@dp.callback_query(F.data.startswith("blvb_"))
async def blvb_t(cb: CallbackQuery, state: FSMContext):
    _, c, bt = cb.data.split("_", 2)
    b = await db.get_builds(c)
    cur = b.get(bt, 0)
    await state.update_data(blv_c=c, blv_bt=bt)
    en = await language_of(cb) == "en"
    yd = html.escape(await db.building_yield_desc(c, bt, cur, "en" if en else "fa"))
    text = f"🏭 <b>{bt}</b> — {db.country_label(c, 'en') if en else c}\n📈 {'Current level' if en else 'لول فعلی'}: <b>{cur}</b>\n💡 {'Current yield' if en else 'بازدهی فعلی'}: {yd}\n\n{'Choose + / − or enter a level:' if en else '➕ / ➖ بزن، یا لول دلخواه بنویس:'}"
    pairs = [("➕ Increase by one" if en else "➕ یکی بالا", f"blvp_{c}_{bt}"), ("➖ Decrease by one" if en else "➖ یکی پایین", f"blvm_{c}_{bt}"), ("✍️ Set level" if en else "✍️ لول دلخواه", f"blvw_{c}_{bt}"), ("↩️ Back" if en else "↩️ برگشت", f"blv_{c}")]
    await cb.message.answer(text, parse_mode="HTML", reply_markup=ikb2(pairs))
    await cans(cb)
@dp.callback_query(F.data.startswith("blvp_"))
async def blvp_do(cb: CallbackQuery):
    _, c, bt = cb.data.split("_", 2)
    old = (await db.get_builds(c)).get(bt, 0)
    ok = await db.set_building_level(c, bt, old + 1)
    en = await language_of(cb) == "en"
    if ok is True:
        eid = await db.push_undo(cb.from_user.id, f"لول {bt} {c}", "level", c=c, bt=bt, old=old)
        yd = html.escape(await db.building_yield_desc(c, bt, old + 1, "en" if en else "fa"))
        text = f"🎉 <b>Level increased</b>\n🏭 {bt} {db.country_label(c, 'en')}: {old} → {old+1}\n💡 New yield: {yd}" if en else f"🎉 <b>ارتقا موفق</b>\n🏭 {bt} {c}: لول {old} ← {old+1}\n💡 بازدهی جدید: {yd}"
        await cb.message.answer(text, parse_mode="HTML", reply_markup=ikb([("↩️ Restore previous level" if en else "↩️ برگردان به لول قبلی", f"undo_{eid}")]))
    else:
        await cb.message.answer("⚠️ <b>Cannot increase level</b>\nThe cap has been reached." if en else "⚠️ <b>ارتقا ناموفق</b>\nبه سقف مجاز رسیده‌ای.", parse_mode="HTML")
    await cans(cb)
@dp.callback_query(F.data.startswith("blvm_"))
async def blvm_do(cb: CallbackQuery):
    _, c, bt = cb.data.split("_", 2)
    old = (await db.get_builds(c)).get(bt, 0)
    if old <= 0:
        await cb.message.answer(await localized(cb, "⚠️ لول از این پایین‌تر نمی‌رود (صفر است).", "⚠️ The level is already zero.")); await cans(cb); return
    await db.set_building_level(c, bt, old - 1)
    eid = await db.push_undo(cb.from_user.id, f"لول {bt} {c}", "level", c=c, bt=bt, old=old)
    en = await language_of(cb) == "en"
    yd = html.escape(await db.building_yield_desc(c, bt, old - 1, "en" if en else "fa"))
    text = f"🔻 <b>Level decreased</b>\n🏭 {bt} {db.country_label(c, 'en')}: {old} → {old-1}\n💡 New yield: {yd}" if en else f"🔻 <b>کاهش لول انجام شد</b>\n🏭 {bt} {c}: لول {old} ← {old-1}\n💡 بازدهی جدید: {yd}"
    await cb.message.answer(text, parse_mode="HTML", reply_markup=ikb([("↩️ Restore previous level" if en else "↩️ برگردان به لول قبلی", f"undo_{eid}")]))
    await cans(cb)
@dp.callback_query(F.data.startswith("blvw_"))
async def blvw_t(cb: CallbackQuery, state: FSMContext):
    _, c, bt = cb.data.split("_", 2)
    await state.update_data(blv_c=c, blv_bt=bt)
    await cb.message.answer(await localized(cb, "لول دلخواه را بنویس (عدد):", "Enter the desired building level (number):"), reply_markup=ckb())
    await state.set_state(A.blv_state); await cans(cb)
@dp.message(A.blv_state)
async def blv_save(m: Message, state: FSMContext):
    d = await state.get_data()
    c, bt = d.get("blv_c",""), d.get("blv_bt","")
    v = parse_num(m.text)
    if v is None or v < 0: await m.answer(await localized(m, "❌ عدد معتبر بزرگتر یا مساوی صفر.", "❌ Enter a nonnegative whole number."), reply_markup=ckb()); return
    old = (await db.get_builds(c)).get(bt, 0)
    ok = await db.set_building_level(c, bt, v)
    if ok is True:
        eid = await db.push_undo(m.from_user.id, f"لول {bt} {c}", "level", c=c, bt=bt, old=old)
        en = await language_of(m) == "en"
        yd = html.escape(await db.building_yield_desc(c, bt, v, "en" if en else "fa"))
        text = f"🎉 <b>Level set</b>\n🏭 {bt} {db.country_label(c, 'en')}: {old} → {v}\n💡 New yield: {yd}" if en else f"🎉 <b>لول تنظیم شد</b>\n🏭 {bt} {c}: لول {old} ← {v}\n💡 بازدهی جدید: {yd}"
        await m.answer(text, parse_mode="HTML", reply_markup=ikb([(f"↩️ Restore level {old}" if en else f"↩️ برگردان به لول {old}", f"undo_{eid}")]))
    else: await m.answer(await localized(m, "❌ بیشتر از سقف مجاز است.", "❌ Above this building's level cap."), reply_markup=ak(m))
    await state.clear()
@dp.callback_query(F.data.startswith("cap_"))
async def cap_t(cb: CallbackQuery, state: FSMContext):
    c = cb.data[4:]; co = await db.get_country(c)
    if not co:
        await cb.answer("Unknown country / کشور نامعتبر", show_alert=True); return
    await delmsg(cb)
    en = await language_of(cb) == "en"
    title = db.country_label(c, "en") if en else c
    text = f"🔧 <b>Upgrade caps — {title}</b>\n🏭 Refinery: {co[3]}\n🪨 Steel: {co[4]}\n⚙️ Aluminum: {co[5]}" if en else f"🔧 <b>سقف ارتقا {c}</b>\n🏭 پالایشگاه: {co[3]}\n🪨 فولاد: {co[4]}\n⚙️ آلومینیوم: {co[5]}"
    pairs = [("🏭 Refinery" if en else "🏭 پالایشگاه", f"capb_{c}_refinery"), ("🪨 Steel" if en else "🪨 فولاد", f"capb_{c}_steel"), ("⚙️ Aluminum" if en else "⚙️ آلومینیوم", f"capb_{c}_aluminum"), ("↩️ Back" if en else "↩️ برگشت", f"cs_{c}")]
    await cb.message.answer(text, parse_mode="HTML", reply_markup=ikb3(pairs))
    await cans(cb)
@dp.callback_query(F.data.startswith("capb_"))
async def capb_t(cb: CallbackQuery, state: FSMContext):
    _, c, bt = cb.data.split("_", 2)
    if bt not in {"refinery", "steel", "aluminum"}:
        await cb.answer("Invalid building / ساختمان نامعتبر", show_alert=True); return
    await state.update_data(cc=c, cbt=bt)
    names = {"refinery":"پالایشگاه","steel":"فولاد","aluminum":"آلومینیوم"}
    co = await db.get_country(c)
    if not co:
        await cb.answer("Unknown country / کشور نامعتبر", show_alert=True); return
    cur = {"refinery":co[3],"steel":co[4],"aluminum":co[5]}[bt]
    en = await language_of(cb) == "en"
    label = {"refinery":"Refinery", "steel":"Steel", "aluminum":"Aluminum"}[bt] if en else names[bt]
    text = f"🔧 {label} cap for {db.country_label(c, 'en')}: currently {cur}\nEnter a new number or tap one:" if en else f"🔧 سقف {label} برای {c}: الان {cur}\nعدد جدید یا دکمه:"
    await cb.message.answer(text, parse_mode="HTML", reply_markup=ikb3([(str(x), f"capv_{x}") for x in (5,10,15,20,25,30,35)] + [("❌ Cancel" if en else "❌ لغو","cancel_op")]))
    await state.set_state(A.cap); await cans(cb)
@dp.callback_query(F.data.startswith("capv_"))
async def capv_do(cb: CallbackQuery, state: FSMContext):
    d = await state.get_data()
    country, building = d.get("cc", ""), d.get("cbt", "")
    co2 = await db.get_country(country) if country else None
    if not co2 or building not in {"refinery", "steel", "aluminum"}:
        await cb.answer("⚠️ دوباره ساختمان را انتخاب کن. / Select the building again.", show_alert=True)
        return
    oldc = {"refinery":co2[3],"steel":co2[4],"aluminum":co2[5]}[building]
    value = parse_num(cb.data[5:])
    ok = await db.set_cap(country, building, value) if value is not None else False
    if ok:
        eid = await db.push_undo(cb.from_user.id, f"سقف {building} {country}", "cap", c=country, bt=building, old=oldc)
        await cb.message.answer("✅ سقف جدید ثبت شد.", reply_markup=ikb([(f"↩️ برگردان به {oldc}", f"undo_{eid}")]))
    else: await cb.message.answer("❌", reply_markup=ak(cb))
    await state.clear(); await cans(cb)
@dp.message(A.cap)
async def cap_do(m: Message, state: FSMContext):
    d = await state.get_data()
    v = parse_num(m.text)
    country, building = d.get("cc", ""), d.get("cbt", "")
    co = await db.get_country(country) if country else None
    if v is None or not co or building not in {"refinery", "steel", "aluminum"}:
        await m.answer("❌ عدد یا ساختمان نامعتبر است. / Invalid number or building.", reply_markup=ckb())
        return
    old = {"refinery":co[3], "steel":co[4], "aluminum":co[5]}[building]
    if not await db.set_cap(country, building, v):
        await m.answer("❌ سقف باید بین ۰ تا ۱۰۰ باشد. / Cap must be 0–100.", reply_markup=ckb())
        return
    eid = await db.push_undo(m.from_user.id, f"سقف {building} {country}", "cap", c=country, bt=building, old=old)
    await m.answer(await localized(m, "✅ سقف جدید ثبت شد.", "✅ New cap saved."), reply_markup=ikb([(f"↩️ Restore {old}" if await language_of(m) == "en" else f"↩️ برگردان به {old}", f"undo_{eid}")]))
    await state.clear()
@dp.callback_query(F.data.startswith("sd_"))
async def sd_t(cb: CallbackQuery, state: FSMContext):
    await state.update_data(sc_=cb.data[3:])
    en = await language_of(cb) == "en"
    pairs = [("NATO" if en else "ناتو","sn_ناتو"),("Moscow Pact" if en else "پیمان مسکو","sn_پیمان مسکو"),("Shanghai Pact" if en else "پیمان شانگهای","sn_پیمان شانگهای"),("Neutral" if en else "بی‌طرف","sn_بی‌طرف")]
    await cb.message.answer("New faction:" if en else "ساید جدید:", reply_markup=ikb2(pairs))
    await cans(cb)
@dp.callback_query(F.data.startswith("sn_"))
async def sn_do(cb: CallbackQuery, state: FSMContext):
    d = await state.get_data(); ok,msg = await db.change_side(d.get("sc_",""), cb.data[3:])
    en = await language_of(cb) == "en"
    text = ("✅ Faction changed." if ok else "❌ This country cannot change faction.") if en else ("✅ " if ok else "❌ ")+msg
    await cb.message.answer(text, reply_markup=ak(cb)); await state.clear(); await cans(cb)
@dp.callback_query(F.data.startswith("ab_"))
async def ab_t(cb: CallbackQuery, state: FSMContext):
    await state.update_data(ab_c=cb.data[3:])
    await cb.message.answer(await localized(cb, "نام تولیدی:", "Custom building name:"), reply_markup=ckb())
    await state.set_state(A.ab_name); await cans(cb)
@dp.message(A.ab_name)
async def ab_name(m: Message, state: FSMContext):
    name = (m.text or "").strip()
    if not name or len(name) > 100:
        await m.answer("❌ نام معتبر تا ۱۰۰ نویسه بفرست. / Enter a name up to 100 characters.", reply_markup=ckb()); return
    await state.update_data(ab_name=name)
    await m.answer(await localized(m, "نوع بازدهی (money/oil/steel/aluminum):", "Resource produced (money/oil/steel/aluminum):"), reply_markup=ckb())
    await state.set_state(A.ab_restype)
@dp.message(A.ab_restype)
async def ab_restype(m: Message, state: FSMContext):
    if m.text not in ("money","oil","steel","aluminum"): await m.answer("❌ یکی از: money, oil, steel, aluminum", reply_markup=ckb()); return
    await state.update_data(ab_restype=m.text)
    await m.answer(await localized(m, "بازدهی به ازای هر لول (عدد):", "Yield per level (number):"), reply_markup=ckb())
    await state.set_state(A.ab_per)
@dp.message(A.ab_per)
async def ab_per(m: Message, state: FSMContext):
    v = parse_float(m.text)
    if v is None or v < 0: await m.answer("❌ عدد نامنفی بنویس. / Enter a nonnegative number.", reply_markup=ckb()); return
    await state.update_data(ab_per=v)
    await m.answer(await localized(m, "هزینه پول به ازای هر لول (عدد):", "Money cost per level (number):"), reply_markup=ckb())
    await state.set_state(A.ab_cost)
@dp.message(A.ab_cost)
async def ab_cost(m: Message, state: FSMContext):
    v = parse_float(m.text)
    if v is None or v < 0: await m.answer("❌ عدد نامنفی بنویس. / Enter a nonnegative number.", reply_markup=ckb()); return
    await state.update_data(ab_cost=v)
    await m.answer(await localized(m, "حداکثر لول (عدد):", "Maximum level (1–100):"), reply_markup=ckb())
    await state.set_state(A.ab_max)
@dp.message(A.ab_max)
async def ab_max(m: Message, state: FSMContext):
    v = parse_num(m.text)
    if v is None or not 1 <= v <= 100: await m.answer("❌ سطح نهایی باید بین ۱ تا ۱۰۰ باشد. / Maximum level must be 1–100.", reply_markup=ckb()); return
    d = await state.get_data()
    bid = await db.add_custom_build(d["ab_c"], d["ab_name"], d["ab_restype"], d["ab_per"], d["ab_cost"], 0, v)
    eid = await db.push_undo(m.from_user.id, f"تولیدی {d['ab_name']}", "del_build", bid=bid)
    en = await language_of(m) == "en"
    text = f"✅ Custom building {d['ab_name']} added (ID: {bid})." if en else f"✅ تولیدی {d['ab_name']} اضافه شد (ID: {bid})."
    await m.answer(text, reply_markup=ikb([("↩️ Delete this building" if en else "↩️ حذف این تولیدی", f"undo_{eid}")]))
    await state.clear()
@dp.callback_query(F.data.startswith("sc_"))
async def sc_t(cb: CallbackQuery, state: FSMContext):
    c = cb.data[3:]
    await state.update_data(scc=c)
    await delmsg(cb)
    en = await language_of(cb) == "en"
    pairs = [(SC_CATS_EN[code] if en else label, f"scc_{code}") for code, label in SC_CATS]
    pairs.append(("↩️ Back" if en else "↩️ برگشت", f"cs_{c}"))
    await cb.message.answer(f"🏅 {'Score' if en else 'امتیازدهی به'} {db.country_label(c, 'en') if en else c} — {'choose a category:' if en else 'دسته را بزن:'}", reply_markup=ikb2(pairs))
    await cans(cb)
@dp.callback_query(F.data.startswith("scc_"))
async def scc_t(cb: CallbackQuery, state: FSMContext):
    code = cb.data[4:]
    if code not in dict(SC_CATS):
        await cb.answer("Invalid category / دسته نامعتبر", show_alert=True); return
    await state.update_data(scat=code)
    en = await language_of(cb) == "en"
    label = SC_CATS_EN[code] if en else dict(SC_CATS)[code]
    guide = "Enter a number:\n• Plain: replace category total\n• Plus: add to the total\n• Minus: subtract from the total\n• Percent: adjust by that share of the current total" if en else "عدد را بنویس:\n• عدد ساده: مجموع دسته روی همین عدد می‌رود\n• با مثبت: به مجموع اضافه می‌شود\n• با منفی: از مجموع کم می‌شود\n• با درصد: همان درصد از مجموع فعلی"
    await cb.message.answer(f"🏅 {'Category' if en else 'دسته'} <b>{label}</b>\n\n{guide}", parse_mode="HTML", reply_markup=ckb())
    await state.set_state(A.sc); await cans(cb)
@dp.message(A.sc)
async def sc_do(m: Message, state: FSMContext):
    d = await state.get_data()
    c = d.get("scc",""); cat = d.get("scat","")
    if not c or not cat:
        await m.answer(await localized(m, "❌ ابتدا کشور و دسته را از منوی امتیازدهی انتخاب کن.", "❌ Select a country and category from the score menu first."), reply_markup=ak(m)); await state.clear(); return
    v, mode = parse_signed(m.text)
    if v is None: await m.answer(await localized(m, "❌ عدد معتبر بنویس.", "❌ Enter a valid number."), reply_markup=ckb()); return
    cur = await db.get_score_cat(c, cat)
    if mode == "abs": new = int(v); delta = new - cur
    else:
        delta = int(v) if mode == "rel" else int(cur * v / 100.0)
        new = cur + delta
    await db.set_score(c, cat, new)
    seq = len(await db.list_score_entries(c)) + 1
    await db.add_score_entry(c, f"{cat} {seq:02d}", delta)
    total = await db.score_of(c)
    eid = await db.push_undo(m.from_user.id, f"امتیاز {cat} {c}", "score", c=c, cat=cat, old=cur)
    en = await language_of(m) == "en"
    text = f"✅ {SC_CATS_EN[cat]} score saved for {db.country_label(c, 'en')}.\nChange: {delta:+,}\nCategory total: {new:,}\nCountry total: {total:,}\nAlso shown on the country sheet." if en else f"✅ امتیاز دسته «{cat}» برای {c} ثبت شد.\nتغییر: {delta:+,}\nمجموع دسته: {new:,}\nمجموع کشور: {total:,}\n(در برگه کشور هم نوشته شد)"
    await m.answer(text, reply_markup=ikb([(f"↩️ Restore score to {cur:,}" if en else f"↩️ برگردان امتیاز به {cur:,}", f"undo_{eid}")]))
    await state.clear()
@dp.callback_query(F.data.startswith("crl_"))
async def crl_list(cb: CallbackQuery):
    c = cb.data[4:]; roles = await db.list_roles(c)
    await delmsg(cb)
    if not roles: await cb.message.answer("رولی ثبت نشده است.", reply_markup=ikb([("↩️ برگشت", f"cs_{c}")])); await cans(cb); return
    for rid,kind,text,cat in roles[:10]:
        await safe_send(cb, f"#{rid} [{kind}] — {c}\n\n{text}")
        await cb.message.answer("↳ عملیات:", reply_markup=ikb2([("🏅 امتیازدهی", f"sc_{c}"), ("🗑 حذف", f"rld_{rid}"), ("↩️ برگشت", f"cs_{c}")]))
    await cans(cb)
@dp.callback_query(F.data.startswith("rld_"))
async def rl_del(cb: CallbackQuery):
    await db.del_role(int(cb.data[4:]))
    await cb.message.answer("✅ حذف شد.", reply_markup=ak(cb)); await cans(cb)
@dp.callback_query(F.data.startswith("pp_"))
async def pp_view(cb: CallbackQuery, state: FSMContext):
    c = cb.data[3:]
    ps = await db.get_parliament_state(c)
    co = await db.get_country(c)
    if not co:
        await cb.answer("Unknown country / کشور نامعتبر", show_alert=True); return
    en = await language_of(cb) == "en"
    title = db.country_label(c, "en") if en else c
    current = html.escape(ps or ("Normal" if en else "عادی"))
    kind = html.escape(co[9] or "—")
    txt = f"🏛 <b>Parliament — {title}</b>\n\nType: {kind}\nCurrent state: {current}\n\nStates:\n• Empty: normal\n• deadlock:N: party deadlock\n• plan: special economic zones\n• cooldown:N: coalition cooldown" if en else f"🏛 <b>پارلمان {title}</b>\n\nنوع: {kind}\nوضعیت فعلی: {current}\n\nحالت‌ها:\n• خالی: عادی\n• deadlock:N: بن‌بست حزبی\n• plan: مناطق ویژه اقتصادی\n• cooldown:N: شکنندگی ائتلاف"
    await cb.message.answer(txt, parse_mode="HTML", reply_markup=ikb2([("✏️ Edit state" if en else "✏️ تغییر وضعیت", f"ps_{c}"), ("↩️ Back" if en else "↩️ برگشت", f"cs_{c}")]))
    await state.update_data(pp_c=c); await cans(cb)
@dp.callback_query(F.data.startswith("ps_"))
async def ps_edit(cb: CallbackQuery, state: FSMContext):
    await state.update_data(pp_c=cb.data[3:])
    await cb.message.answer(await localized(cb, "وضعیت جدید (مثال: deadlock:3 یا plan یا cooldown:2 یا خالی):", "New state (for example: deadlock:3, plan, cooldown:2, or empty):"), reply_markup=ckb())
    await state.set_state(A.parl_state); await cans(cb)
@dp.message(A.parl_state)
async def ps_save(m: Message, state: FSMContext):
    d = await state.get_data()
    c = d.get("pp_c","")
    value = (m.text or "").strip()
    if not value and m.text is None:
        await m.answer("❌ متن بفرست. / Send text.", reply_markup=ckb()); return
    new_state = value if value and value.lower() not in {"خالی", "empty"} else ""
    if len(new_state) > 100:
        await m.answer("❌ وضعیت باید حداکثر ۱۰۰ نویسه باشد. / State must be at most 100 characters.", reply_markup=ckb()); return
    oldps = await db.get_parliament_state(c)
    await db.set_parliament_state(c, new_state)
    await db.log_event("parliament", f"پارلمان {c} به حالت '{new_state or 'عادی'}' تغییر کرد", c, "high")
    eid = await db.push_undo(m.from_user.id, f"پارلمان {c}", "parl", c=c, old=oldps)
    en = await language_of(m) == "en"
    current_label = new_state or ("Normal" if en else "عادی")
    previous_label = oldps or ("Normal" if en else "عادی")
    text = f"✅ Parliament state for {db.country_label(c, 'en')} set to '{current_label}'." if en else f"✅ وضعیت پارلمان {c} به '{current_label}' تغییر کرد."
    await m.answer(text, reply_markup=ikb([(f"↩️ Restore '{previous_label}'" if en else f"↩️ برگردان به '{previous_label}'", f"undo_{eid}")]))
    await state.clear()
@dp.callback_query(F.data.startswith("rs_"))
async def rs_t(cb: CallbackQuery, state: FSMContext):
    await state.update_data(rs_c=cb.data[3:])
    await cb.message.answer(await localized(cb, "⚠️ برای ریست کشور، تایپ کن:\nRESET_CONFIRM", "⚠️ To reset this country, type:\nRESET_CONFIRM"), reply_markup=ckb())
    await state.set_state(A.reset_confirm); await cans(cb)
@dp.message(A.reset_confirm)
async def rs_do(m: Message, state: FSMContext):
    if (m.text or "").strip() == "RESET_CONFIRM":
        d = await state.get_data(); country = d.get("rs_c", "")
        if not await db.get_country(country):
            await m.answer(await localized(m, "❌ کشور نامعتبر است.", "❌ Country not found."), reply_markup=ak(m))
        else:
            await db.reset_country(country)
            await m.answer(await localized(m, f"✅ {country} ریست شد.", f"✅ {db.country_label(country, 'en')} reset."), reply_markup=ak(m))
    else: await m.answer(await localized(m, "❌ کد اشتباه.", "❌ Confirmation text did not match."), reply_markup=ckb())
    await state.clear()
@dp.callback_query(F.data.startswith("kk_"))
async def kk_t(cb: CallbackQuery, state: FSMContext):
    await state.update_data(kk_c=cb.data[3:])
    await cb.message.answer(await localized(cb, "⚠️ برای اخراج پلیر، تایپ کن:\nKICK_CONFIRM", "⚠️ To detach this country's commander, type:\nKICK_CONFIRM"), reply_markup=ckb())
    await state.set_state(A.kick_confirm); await cans(cb)
@dp.message(A.kick_confirm)
async def kk_do(m: Message, state: FSMContext):
    if (m.text or "").strip() == "KICK_CONFIRM":
        d = await state.get_data(); country = d.get("kk_c", "")
        detached = await db.kick_player(country) if await db.get_country(country) else False
        await m.answer(await localized(m, f"✅ فرماندهٔ {country} جدا شد." if detached else "⚠️ فرمانده‌ای برای جدا کردن نیست.", f"✅ Commander of {db.country_label(country, 'en')} detached." if detached else "⚠️ No commander is assigned to this country."), reply_markup=ak(m))
    else: await m.answer(await localized(m, "❌ کد اشتباه.", "❌ Confirmation text did not match."), reply_markup=ckb())
    await state.clear()

@dp.message(F.text=="⚔️ رویدادها و رسانه")
async def aevents(m: Message):
    if not await db.is_admin(m.from_user.id): return
    await m.answer("انتخاب کن:", reply_markup=ikb2([
        ("🎬 مدیریت رسانه","ev_m"),("🚫 لیست سیاه بیانیه","ev_b"),("🪖 لاگ ارتش‌ها","ev_a")]))
@dp.callback_query(F.data=="ev_m")
async def ev_m(cb: CallbackQuery, state: FSMContext):
    await delmsg(cb)
    en = await language_of(cb) == "en"
    pairs = [("➕ Custom key" if en and key == "md_custom" else key.replace("_", " ").title() if en else label, f"md_{key}") for key,label in db.MEDIA_KEYS]
    pairs.append(("↩️ Back" if en else "↩️ برگشت", "bk_events"))
    await cb.message.answer("Choose a media key, then upload a video:" if en else "کلید رسانه، سپس ویدیو:", reply_markup=ikb(pairs)); await cans(cb)
@dp.callback_query(F.data=="md_md_custom")
async def md_ck(cb: CallbackQuery, state: FSMContext):
    await cb.message.answer(await localized(cb, "نام کلید (مثل missile_S-300PS):", "Media key (for example missile_S-300PS):"), reply_markup=ckb())
    await state.set_state(A.mkey); await cans(cb)
@dp.message(A.mkey)
async def mkey_do(m: Message, state: FSMContext):
    key = (m.text or "").strip()
    if not key or len(key) > 100:
        await m.answer("❌ کلید معتبر تا ۱۰۰ نویسه بفرست. / Enter a key up to 100 characters.", reply_markup=ckb()); return
    await state.update_data(mk=key)
    await m.answer(await localized(m, "ویدیو بفرست:", "Upload a video:"), reply_markup=ckb()); await state.set_state(A.media)
@dp.callback_query(F.data.startswith("md_"))
async def md_t(cb: CallbackQuery, state: FSMContext):
    await state.update_data(mk=cb.data[3:])
    await cb.message.answer(await localized(cb, "ویدیو بفرست:", "Upload a video:"), reply_markup=ckb())
    await state.set_state(A.media); await cans(cb)
@dp.message(A.media)
async def media_do(m: Message, state: FSMContext):
    if not m.video: await m.answer(await localized(m, "❌ ویدیو بفرست.", "❌ Upload a video."), reply_markup=ckb()); return
    d = await state.get_data()
    oldf = await db.get_media(d["mk"])
    await db.set_media(d["mk"], m.video.file_id)
    eid = await db.push_undo(m.from_user.id, f"رسانه {d['mk']}", "media", key=d["mk"], old=oldf or "")
    await m.answer(await localized(m, f"✅ {d['mk']} ذخیره شد.", f"✅ {d['mk']} saved."), reply_markup=ikb([("↩️ Restore previous media" if await language_of(m) == "en" else "↩️ برگردان رسانه قبلی", f"undo_{eid}")]))
    await state.clear()
@dp.callback_query(F.data=="ev_b")
async def ev_b(cb: CallbackQuery):
    await delmsg(cb)
    lang = await language_of(cb)
    await cb.message.answer("Choose a country to toggle statement access:" if lang == "en" else "کشور (تغییر وضعیت):", reply_markup=ikb2([(db.country_label(c, lang), f"bl_{c}") for c in await db.all_countries()]+[("↩️ Back" if lang == "en" else "↩️ برگشت","bk_events")])); await cans(cb)
@dp.callback_query(F.data.startswith("bl_"))
async def bl_do(cb: CallbackQuery):
    c = cb.data[3:]
    if not await db.get_country(c):
        await cb.answer("Unknown country / کشور نامعتبر", show_alert=True); return
    if await db.bl_is(c):
        await db.bl_del(c)
        text = await localized(cb, f"✅ {c} آزاد شد.", f"✅ Statements enabled for {db.country_label(c, 'en')}.")
    else:
        await db.bl_add(c)
        text = await localized(cb, f"🚫 {c} ممنوع شد.", f"🚫 Statements disabled for {db.country_label(c, 'en')}.")
    await cb.message.answer(text, reply_markup=ak(cb))
    await cans(cb)
@dp.callback_query(F.data=="ev_a")
async def ev_a(cb: CallbackQuery):
    ls = await db.get_logs(t="army", lim=10)
    await delmsg(cb)
    if not ls: await cb.message.answer(await localized(cb, "لاگ ارتشی نیست.", "No army logs yet."), reply_markup=ak(cb)); await cans(cb); return
    for lid,et,det,co,imp,cat in ls:
        await safe_send(cb, f"#{lid} [{et}] — {co or '—'}\n{det}\n📅 {str(cat)[:16]}")
        await cb.message.answer("↳", reply_markup=ikb([("🗑 Delete" if await language_of(cb) == "en" else "🗑 حذف", f"dl_{lid}")]))
    await cans(cb)

@dp.message(F.text=="📊 اقتصاد و امتیاز")
async def aecon(m: Message):
    if not await db.is_admin(m.from_user.id): return
    await m.answer("انتخاب کن:", reply_markup=ikb2([
        ("🏅 امتیازدهی","ec_s"),("📊 جدول امتیاز","ec_b"),("📦 همه تریدها","ec_t"),
        ("📋 مدیریت لاگ","ec_l"),("🔍 جستجو لاگ","ec_q")]))
@dp.callback_query(F.data=="ec_s")
async def ec_s(cb: CallbackQuery):
    await delmsg(cb)
    lang = await language_of(cb)
    await cb.message.answer("Country:" if lang == "en" else "کشور:", reply_markup=ikb2([(db.country_label(c, lang), f"sc_{c}") for c in await db.all_countries()]+[("↩️ Back" if lang == "en" else "↩️ برگشت","bk_econ")])); await cans(cb)
@dp.callback_query(F.data=="ec_b")
async def ec_b(cb: CallbackQuery):
    s = await db.get_scores()
    en = await language_of(cb) == "en"
    if not s:
        await cb.message.answer("No scores yet." if en else "خالی.", reply_markup=ak(cb)); await cans(cb); return
    lines = ["🏆 Leaderboard" if en else "🏆 جدول امتیازها"]
    for i,(c,p) in enumerate(s):
        lines.append(f"\n{i+1}. {db.country_label(c, 'en') if en else c}: {'total' if en else 'مجموع'} {p:,.0f}")
        for cat,cp in await db.scores_detail(c):
            lines.append(f"   • {SC_CATS_EN.get(cat, cat) if en else cat}: {cp:,.0f}")
    await safe_send(cb, "\n".join(lines), ak(cb))
    await cans(cb)
@dp.callback_query(F.data=="ec_t")
async def ec_t(cb: CallbackQuery):
    ts = await db.all_trades()
    en = await language_of(cb) == "en"
    txt = (("📦 Trades:\n" if en else "📦 تریدها:\n") + "\n".join(f"#{i} {db.country_label(fc, 'en') if en else fc} {'→' if en else 'به'} {db.country_label(tc, 'en') if en else tc} | {fmt(fv)} {fg} {'for' if en else 'در برابر'} {fmt(tv)} {tg} [{st}]" for i,fc,tc,fg,fv,tg,tv,st in ts)) if ts else ("No trades yet." if en else "خالی.")
    await cb.message.answer(txt, reply_markup=ak(cb)); await cans(cb)
@dp.callback_query(F.data=="ec_l")
async def ec_l(cb: CallbackQuery):
    await delmsg(cb)
    en = await language_of(cb) == "en"
    labels = ("🪖 March", "💥 Missile", "🤝 Trade", "🎭 Roleplay", "📢 Statement", "🪖 Army", "📊 All") if en else ("🪖 لشکرکشی", "💥 موشک", "🤝 ترید", "🎭 رول", "📢 بیانیه", "🪖 ارتش", "📊 همه")
    opts = list(zip(labels, ("lg_march", "lg_missile", "lg_trade", "lg_role", "lg_tweet", "lg_army", "lg_all"), strict=True))
    await cb.message.answer("Log type:" if en else "نوع لاگ:", reply_markup=ikb2(opts+[("↩️ Back" if en else "↩️ برگشت","bk_econ")])); await cans(cb)
@dp.callback_query(F.data.startswith("lg_"))
async def lg_do(cb: CallbackQuery):
    t = cb.data[3:]
    ls = await db.get_logs(t=(None if t=="all" else t), lim=20)
    await delmsg(cb)
    if not ls: await cb.message.answer(await localized(cb, "لاگی نیست.", "No logs found."), reply_markup=ak(cb)); await cans(cb); return
    for lid,et,det,co,imp,cat in ls:
        await safe_send(cb, f"#{lid} [{et}] — {co or '—'} | 📅 {str(cat)[:16]}\n\n{det}")
        await cb.message.answer("↳", reply_markup=ikb([("🗑 Delete" if await language_of(cb) == "en" else "🗑 حذف", f"dl_{lid}")]))
    await cans(cb)
@dp.callback_query(F.data.startswith("dl_"))
async def dl_do(cb: CallbackQuery):
    await db.del_log(int(cb.data[3:]))
    await cb.message.answer(await localized(cb, "✅ پاک شد.", "✅ Deleted."), reply_markup=ak(cb)); await cans(cb)
@dp.callback_query(F.data=="ec_q")
async def ec_q(cb: CallbackQuery, state: FSMContext):
    await cb.message.answer(await localized(cb, "کلیدواژه:", "Search keyword:"), reply_markup=ckb())
    await state.set_state(A.slog); await cans(cb)
@dp.message(A.slog)
async def slog_do(m: Message, state: FSMContext):
    keyword = (m.text or "").strip()
    if not keyword or len(keyword) > 100:
        await m.answer("❌ کلیدواژهٔ معتبر تا ۱۰۰ نویسه بفرست. / Enter a keyword up to 100 characters.", reply_markup=ckb()); return
    ls = await db.search_logs(keyword)
    if not ls: await m.answer(await localized(m, "نتیجه‌ای نیست.", "No results."), reply_markup=ak(m)); await state.clear(); return
    for lid,et,det,co,imp,cat in ls:
        await m.answer(f"#{lid} [{et}] — {co or '—'}\n{det[:1500]}\n📅 {str(cat)[:16]}", reply_markup=ikb([("🗑 Delete" if await language_of(m) == "en" else "🗑 حذف", f"dl_{lid}")]))
    await state.clear()

@dp.message(F.text=="🔐 امنیت و ریست")
async def asecurity(m: Message):
    if not await db.is_admin(m.from_user.id): return
    await m.answer("⚠️ بخش حساس. انتخاب کن:", reply_markup=ikb3([
        ("🔄 ریست کشور","sec_rs"),("🚫 اخراج پلیر","sec_kk"),("💣 ریست کامل","sec_wa")]))
@dp.callback_query(F.data=="sec_rs")
async def sec_rs(cb: CallbackQuery):
    await delmsg(cb)
    await cb.message.answer("کشور:", reply_markup=ikb2([(c, f"rs_{c}") for c in await db.all_countries()])); await cans(cb)
@dp.callback_query(F.data=="sec_kk")
async def sec_kk(cb: CallbackQuery):
    await delmsg(cb)
    await cb.message.answer("کشور:", reply_markup=ikb2([(c, f"kk_{c}") for c in await db.all_countries()])); await cans(cb)
@dp.callback_query(F.data=="sec_wa")
async def sec_wa(cb: CallbackQuery, state: FSMContext):
    await cb.message.answer(await localized(cb, "💣 برای ریست کامل همه‌چیز، تایپ کن:\nWIPE_ALL", "💣 To clear all campaign data and restore the template, type:\nWIPE_ALL"), reply_markup=ckb())
    await state.set_state(A.wipe_confirm); await cans(cb)
@dp.message(A.wipe_confirm)
async def wa_do(m: Message, state: FSMContext):
    if (m.text or "").strip() == "WIPE_ALL":
        await db.wipe_all(); await m.answer(await localized(m, "✅ همه‌چیز ریست شد.", "✅ Campaign data cleared and template restored."), reply_markup=ak(m))
    else: await m.answer(await localized(m, "❌ کد اشتباه.", "❌ Confirmation text did not match."), reply_markup=ckb())
    await state.clear()


@dp.callback_query(F.data=="undo_menu")
async def undo_menu(cb: CallbackQuery):
    rows = await db.list_undo(cb.from_user.id, 6)
    if not rows: await cb.message.answer(await localized(cb, "↩️ موردی برای برگرداندن نیست.", "↩️ No changes to undo."), reply_markup=ak(cb)); await cans(cb); return
    await cb.message.answer(await localized(cb, "↩️ آخرین کارهای تو — برای برگرداندن بزن:", "↩️ Your recent changes — select one to undo:"), reply_markup=ikb([(f"{lab} | {str(ct)[:16]}", f"undo_{i}") for i,lab,k,ct in rows]))
    await cans(cb)
@dp.callback_query(F.data.startswith("undox_"))
async def undox_do(cb: CallbackQuery):
    eid = int(cb.data[6:])
    row = await db.get_undo(eid)
    if not row:
        await cb.message.answer(await localized(cb, "⚠️ این مورد پیدا نشد یا قبلاً برگردانده شده.", "⚠️ This change is missing or was already undone."), reply_markup=ak(cb)); await cans(cb); return
    _id, admin_tg, label, kind, args = row
    if admin_tg != cb.from_user.id:
        try: await cb.answer(await localized(cb, "⛔ فقط همان ادمین می‌تواند برگرداند.", "⛔ Only the administrator who made this change can undo it."), show_alert=True)
        except Exception: pass
        return
    try:
        if kind=="res": await db.set_res(args["c"], args["f"], args["old"])
        elif kind=="personnel": await db.set_personnel(args["c"], args["cat"], args["old"])
        elif kind=="pilots": await db.set_pilots(args["c"], args["lv"], args["old"])
        elif kind=="level":
            if not await db.set_building_level(args["c"], args["bt"], args["old"]):
                raise ValueError("building level could not be restored")
        elif kind=="cap":
            if not await db.set_cap(args["c"], args["bt"], args["old"]):
                raise ValueError("building cap could not be restored")
        elif kind=="flag_toggle": await db.toggle_flag(args["c"], args["f"])
        elif kind=="oil": await db.set_oil_price(args["old"])
        elif kind=="score":
            await db.set_score(args["c"], args["cat"], args["old"])
            await db.del_last_score_entry(args["c"])
        elif kind=="units": await db.set_units(args["c"], args["unit"], args["old"])
        elif kind=="president": await db.set_president(args["c"], args["old"])
        elif kind=="info": await db.set_info(args["c"], args["old"])
        elif kind=="parl": await db.set_parliament_state(args["c"], args["old"])
        elif kind=="del_build": await db.del_custom_build_bid(args["bid"])
        elif kind=="media":
            if args.get("old"): await db.set_media(args["key"], args["old"])
            else: await db.clear_media(args["key"])
        elif kind=="modif": await db.set_modif(args["c"], args["target"], args["old"])
        elif kind=="shop_active":
            if not await db.set_shop_item_active(args["country"], args["unit"], args["old"]):
                raise ValueError("shop item no longer exists")
        elif kind=="yield_batch":
            await db.restore_yield_state(args["s"])
        else: raise ValueError(kind)
        await db.del_undo(eid)
        text = await localized(cb, f"✅ <b>برگشت موفق</b>\n↩️ «{html.escape(label)}» به حالت قبل برگشت.", f"✅ <b>Undo complete</b>\n↩️ Restored: {html.escape(label)}")
        await cb.message.answer(text, parse_mode="HTML", reply_markup=ak(cb))
    except Exception as e:
        LOGGER.exception("Undo failed kind=%s id=%s", kind, eid)
        await cb.message.answer(await localized(cb, f"⚠️ <b>برگرداندن ناموفق</b>\n{html.escape(str(e))}", f"⚠️ <b>Undo failed</b>\n{html.escape(str(e))}"), parse_mode="HTML", reply_markup=ak(cb))
    await cans(cb)

@dp.callback_query(F.data.startswith("undo_"))
async def undo_do(cb: CallbackQuery):
    eid = int(cb.data[5:])
    row = await db.get_undo(eid)
    if not row:
        await cb.message.answer(await localized(cb, "⚠️ این مورد پیدا نشد یا قبلاً برگردانده شده.", "⚠️ This change is missing or was already undone."), reply_markup=ak(cb)); await cans(cb); return
    _id, admin_tg, label, kind, args = row
    if admin_tg != cb.from_user.id:
        try: await cb.answer(await localized(cb, "⛔ فقط همان ادمین می‌تواند برگرداند.", "⛔ Only the administrator who made this change can undo it."), show_alert=True)
        except Exception: pass
        return
    en = await language_of(cb) == "en"
    text = f"⚠️ <b>Confirm undo</b>\n↩️ {html.escape(label)}\nRestore the previous value?" if en else f"⚠️ <b>تایید برگرداندن</b>\n↩️ {html.escape(label)}\nمطمئنی می‌خواهی به حالت قبل برگردد؟"
    await cb.message.answer(text, parse_mode="HTML", reply_markup=ikb2([("✅ Restore" if en else "✅ بله، برگردان", f"undox_{eid}"), ("❌ Cancel" if en else "❌ انصراف", "cancel_op")]))
    await cans(cb)

MODIF_TARGETS = [("tax_income","مالیات"),("export_income","صادرات"),("money","خزانه"),("oil","نفت"),("steel","فولاد"),("aluminum","آلومینیوم"),("prod_refinery","تولید نفت"),("prod_steel","تولید فولاد"),("prod_aluminum","تولید آلومینیوم"),("train_aviation","تربیت خلبان"),("bank","بانک"),("satisfaction","رضایت"),("pers_0","شبه‌نظامیان"),("pers_1","سرباز وظیفه"),("pers_2","اسنایپر"),("pers_3","یگان ویژه"),("pers_4","نیرو نخبه"),("pil_1","خلبان لول ۱"),("pil_2","خلبان لول ۲"),("pil_3","خلبان لول ۳"),("pil_4","خلبان لول ۴"),("pil_5","خلبان لول ۵")]

@dp.callback_query(F.data=="bk_build")
async def bk_build(cb: CallbackQuery):
    await pm_build(cb)
@dp.callback_query(F.data=="bk_war")
async def bk_war(cb: CallbackQuery):
    await pm_war(cb)
@dp.callback_query(F.data=="bk_diplo")
async def bk_diplo(cb: CallbackQuery):
    await pm_diplo(cb)
@dp.callback_query(F.data=="bk_econ")
async def bk_econ(cb: CallbackQuery):
    await am_econ(cb)
@dp.callback_query(F.data=="bk_events")
async def bk_events(cb: CallbackQuery):
    await am_events(cb)

@dp.callback_query(F.data.startswith("mdf_"))
async def mdf_t(cb: CallbackQuery):
    c = cb.data[4:]
    mods = await db.get_modifs(c)
    await delmsg(cb)
    lines = [f"📊 <b>درصدهای دائمی {c}</b>", ""]
    if mods:
        for k,vv in mods.items():
            lines.append(f"• {dict(MODIF_TARGETS).get(k,k)}: {vv:+,.0f}%")
    else:
        lines.append("• هنوز درصدی ثبت نشده.")
    lines += ["", "این درصدها در هر اعطای بازدهی اعمال می‌شوند و دائمی‌اند تا وقتی حذفشان کنی.", "روی هر مورد بزن تا تغییر یا حذف کنی:"]
    btns = [(f"{dict(MODIF_TARGETS).get(k,k)}: {mods.get(k,0):+,.0f}%", f"mdft_{c}_{k}") for k,_ in MODIF_TARGETS]
    btns.append(("↩️ برگشت", f"cs_{c}"))
    await cb.message.answer("\n".join(lines), parse_mode="HTML", reply_markup=ikb2(btns))
    await cans(cb)
@dp.callback_query(F.data.startswith("mdft_"))
async def mdft_t(cb: CallbackQuery, state: FSMContext):
    _, c, target = cb.data.split("_", 2)
    await state.update_data(m_c=c, m_t=target)
    cur = (await db.get_modifs(c)).get(target, 0)
    lab = dict(MODIF_TARGETS).get(target, target)
    await cb.message.answer(f"📊 <b>{lab}</b> — درصد فعلی: {cur:+,.0f}%\n\nعدد بنویس:\n• عدد ساده: جایگزین می‌شود (مثال 10)\n• با مثبت: به درصد فعلی اضافه می‌شود (مثال +5)\n• با منفی: از درصد فعلی کم می‌شود (مثال -5)\n• 0: حذف کامل", parse_mode="HTML", reply_markup=ckb())
    await state.set_state(A.modif_pct); await cans(cb)
@dp.message(A.modif_pct)
async def mdf_save(m: Message, state: FSMContext):
    d = await state.get_data(); c = d.get("m_c",""); target = d.get("m_t","")
    if not c or not target:
        await m.answer("❌ ابتدا مورد را انتخاب کن.", reply_markup=ak(m)); await state.clear(); return
    v, mode = parse_signed(m.text)
    if v is None: await m.answer("❌ عدد معتبر بنویس.", reply_markup=ckb()); return
    old = (await db.get_modifs(c)).get(target, 0)
    if v == 0 and mode == "abs": new = 0
    elif mode == "abs": new = v
    else: new = old + v
    await db.set_modif(c, target, new)
    eid = await db.push_undo(m.from_user.id, f"درصد {target} {c}", "modif", c=c, target=target, old=old)
    lab = dict(MODIF_TARGETS).get(target, target)
    if new == 0:
        await m.answer(f"🗑 <b>درصد {lab} حذف شد</b>\n{c}: {old:+,.0f}% ← 0", parse_mode="HTML", reply_markup=ikb([(f"↩️ برگردان به {old:+,.0f}%", f"undo_{eid}")]))
    else:
        await m.answer(f"📊 <b>درصد دائمی ثبت شد</b>\n{lab} {c}: {old:+,.0f}% ← {new:+,.0f}%\n⏳ از نوبت بعدِ بازدهی اعمال می‌شود تا وقتی حذفش کنی.", parse_mode="HTML", reply_markup=ikb([(f"↩️ برگردان به {old:+,.0f}%", f"undo_{eid}")]))
    await state.clear()

def configure_logging() -> None:
    SETTINGS.log_file.parent.mkdir(parents=True, exist_ok=True)
    formatter = logging.Formatter(
        "%(asctime)s %(levelname)s %(name)s %(message)s",
        datefmt="%Y-%m-%dT%H:%M:%S%z",
    )
    console = logging.StreamHandler()
    console.setFormatter(formatter)
    file_handler = logging.handlers.RotatingFileHandler(
        SETTINGS.log_file,
        maxBytes=1_000_000,
        backupCount=3,
        encoding="utf-8",
    )
    file_handler.setFormatter(formatter)
    logging.basicConfig(
        level=getattr(logging, SETTINGS.log_level, logging.INFO),
        handlers=[console, file_handler],
    )


def connection_candidates() -> list[tuple[str, str | None]]:
    candidates: list[tuple[str, str | None]] = []
    if SETTINGS.connection_mode in {"auto", "direct"}:
        candidates.append(("direct", None))
    if SETTINGS.connection_mode in {"auto", "proxy"} and SETTINGS.telegram_proxy_url:
        candidates.append(("configured-proxy", SETTINGS.telegram_proxy_url))
    return candidates


async def supervisor() -> None:
    global bot
    if not BOT_TOKEN:
        raise RuntimeError("BOT_TOKEN is required; copy .env.example to .env")
    await db.init_db()
    delay = 2.0
    while True:
        for mode_name, proxy_url in connection_candidates():
            current_bot: Bot | None = None
            try:
                session = AiohttpSession(proxy=proxy_url, timeout=60)
                current_bot = Bot(token=BOT_TOKEN, session=session)
                identity = await current_bot.get_me()
                bot = current_bot
                await bot.set_my_commands([
                    BotCommand(command="start", description="شروع / Start"),
                    BotCommand(command="help", description="راهنما / Help"),
                    BotCommand(command="language", description="زبان / Language"),
                    BotCommand(command="ping", description="وضعیت / Status"),
                    BotCommand(command="cancel", description="لغو / Cancel"),
                ])
                LOGGER.info("polling started mode=%s bot=@%s", mode_name, identity.username)
                delay = 2.0
                await dp.start_polling(
                    bot,
                    allowed_updates=dp.resolve_used_update_types(),
                    handle_signals=True,
                )
            except asyncio.CancelledError:
                raise
            except Exception:
                LOGGER.exception("Telegram connection failed mode=%s", mode_name)
            finally:
                if current_bot is not None:
                    await current_bot.session.close()
                if bot is current_bot:
                    bot = None
        LOGGER.warning("all connection modes failed; retrying in %.1fs", delay)
        await asyncio.sleep(delay + random.random())
        delay = min(delay * 2, 60.0)


if __name__ == "__main__":
    configure_logging()
    asyncio.run(supervisor())
