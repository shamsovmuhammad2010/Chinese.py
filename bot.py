import os
import threading
from flask import Flask
from telegram import Update
from telegram import InlineKeyboardButton
from telegram import InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder
from telegram.ext import CommandHandler
from telegram.ext import CallbackQueryHandler
from telegram.ext import ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")
CHANNEL_ID = "@chinesecademy"
INSTAGRAM_URL = "https://www.instagram.com/777ccc____"
TELEGRAM_URL = "https://t.me/chinesecademy"
CONTACT_URL = "https://t.me/wamsovv7"
CONTACT_USERNAME = "@wamsovv7"
WALLET_NUMBER = "НОМЕР_КАРТА"
WALLET_NAME = "ИМЯ"
PAID_USERS = set()

web_app = Flask(__name__)

@web_app.route("/")
def home():
    return "Bot is alive!"

def run_flask():
    port = int(os.environ.get("PORT", 10000))
    web_app.run(host="0.0.0.0", port=port)

WELCOME = "🇨🇳 你好! Привет!\n\n"
WELCOME += "Добро пожаловать!\n"
WELCOME += "Chinese Academy_TJ ✨\n\n"
WELCOME += "Сначала попробуй\n"
WELCOME += "бесплатный урок 😋\n\n"
WELCOME += "Это 5 минут!\n"
WELCOME += "Готов?"
def sub_kb():
    kb = []
    r1 = [InlineKeyboardButton(
        "📢 Telegram",
        url=TELEGRAM_URL)]
    r2 = [InlineKeyboardButton(
        "📸 Instagram",
        url=INSTAGRAM_URL)]
    r3 = [InlineKeyboardButton(
        "✅ Я подписался!",
        callback_data="check_sub")]
    kb.append(r1)
    kb.append(r2)
    kb.append(r3)
    return InlineKeyboardMarkup(kb)

def menu_kb():
    kb = []
    r1 = [InlineKeyboardButton(
        "🚀 Бесплатный урок",
        callback_data="mini_start")]
    r2 = [InlineKeyboardButton(
        "💰 Цены",
        callback_data="tariffs")]
    r3 = [InlineKeyboardButton(
        "📚 Как проходит курс?",
        callback_data="about")]
    r4 = [InlineKeyboardButton(
        "✉️ Связаться",
        url=CONTACT_URL)]
    kb.append(r1)
    kb.append(r2)
    kb.append(r3)
    kb.append(r4)
    return InlineKeyboardMarkup(kb)

async def start(update, context):
    txt = "👋 Привет!\n"
    txt += "Сначала подпишись 👇\n\n"
    txt += "1️⃣ Telegram\n"
    txt += "2️⃣ Instagram\n\n"
    txt += "Жми «Я подписался»"
    await update.message.reply_text(
        txt,
        reply_markup=sub_kb())

async def check_sub(update, context):
    q = update.callback_query
    await q.answer()
    uid = q.from_user.id
    try:
        m = await context.bot.get_chat_member(
            CHANNEL_ID, uid)
        if m.status in ["left", "kicked"]:
            txt = "❌ Ты не подписался!\n"
            txt += "Подпишись и жми ещё раз"
            await q.edit_message_text(
                txt,
                reply_markup=sub_kb())
            return
    except Exception:
        pass
    await q.edit_message_text(
        WELCOME,
        reply_markup=menu_kb())

async def about(update, context):
    q = update.callback_query
    await q.answer()
    txt = "📚 Как проходит курс?\n\n"
    txt += "• 15 дней\n"
    txt += "• Каждый день 1 урок\n"
    txt += "• 10 заданий\n"
    txt += "• Слова + тоны + диалоги\n"
    txt += "• В конце HSK 1"
    kb = []
    r1 = [InlineKeyboardButton(
        "⬅️ Назад",
        callback_data="back_menu")]
    r2 = [InlineKeyboardButton(
        "💰 Цены",
        callback_data="tariffs")]
    kb.append(r1)
    kb.append(r2)
    await q.edit_message_text(
        txt,
        reply_markup=InlineKeyboardMarkup(kb))

async def back_menu(update, context):
    q = update.callback_query
    await q.answer()
    await q.edit_message_text(
        WELCOME,
        reply_markup=menu_kb())

async def mini_start(update, context):
    q = update.callback_query
    await q.answer()
    txt = "📖 Задание 1/3 👂\n\n"
    txt += "爸爸 baba - папа\n"
    txt += "Первый звук b или p?"
    kb = []
    r1 = [InlineKeyboardButton(
        "b - как «ба»",
        callback_data="free1_b")]
    r2 = [InlineKeyboardButton(
        "p - как «па»",
        callback_data="free1_p")]
    kb.append(r1)
    kb.append(r2)
    await q.edit_message_text(
        txt,
        reply_markup=InlineKeyboardMarkup(kb))
    async def free1(update, context):
        q = update.callback_query 
    await q.answer()
    if q.data == "free1_b":
        res = "✅ Правильно! baba - папа."
    else:
        res = "Почти! Это baba - папа."
    txt = res + "\n\n"
    txt += "📖 Задание 2/3: Тоны 🎵\n\n"
    txt += "mā (1-й тон) - мама\n"
    txt += "mǎ (3-й тон) - лошадь\n\n"
    txt += "māma - это мама или лошадь?"
    kb = []
    r1 = [InlineKeyboardButton(
        "Мама ❤️",
        callback_data="free2_mama")]
    r2 = [InlineKeyboardButton(
        "Лошадь 🐴",
        callback_data="free2_horse")]
    kb.append(r1)
    kb.append(r2)
    await q.edit_message_text(
        txt,
        reply_markup=InlineKeyboardMarkup(kb))

async def free2(update, context):
    q = update.callback_query
    await q.answer()
    if q.data == "free2_mama":
        res = "✅ Точно! māma - мама!"
    else:
        res = "Ха-ха, нет 😅 māma - мама."
    txt = res + "\n\n"
    txt += "📖 Задание 3/3: 🗣️\n\n"
    txt += "Как сказать «Спасибо»?"
    kb = []
    r1 = [InlineKeyboardButton(
        "谢谢 xièxie",
        callback_data="free3_ok")]
    r2 = [InlineKeyboardButton(
        "你好 nǐ hǎo",
        callback_data="free3_no")]
    r3 = [InlineKeyboardButton(
        "再见 zàijiàn",
        callback_data="free3_no2")]
    kb.append(r1)
    kb.append(r2)
    kb.append(r3)
    await q.edit_message_text(
        txt,
        reply_markup=InlineKeyboardMarkup(kb))

async def free3(update, context):
    q = update.callback_query
    await q.answer()
    if q.data == "free3_ok":
            if q.data == "free3_ok":
        res = "OK! Xie xie - spasibo!"
    else:
        res = "Net! Pravilno: Xie xie!"
    txt = res + "\n\n"
    txt += "Ti proshol urok!\n\n"
    txt += "Ti uzhe viyuchil toni\n"
    txt += "i spasibo.\n\n"
    txt += "A chto budet cherez 15 dney?"
    kb = []
    r1 = [InlineKeyboardButton(
        "Ceni",
        callback_data="tariffs")]
    r2 = [InlineKeyboardButton(
        "Svyazatsya",
        url=CONTACT_URL)]
    kb.append(r1)
    kb.append(r2)
    await q.edit_message_text(
        txt,
        reply_markup=InlineKeyboardMarkup(kb))

async def tariffs(update, context):
    q = update.callback_query
    await q.answer()
    txt = "Skidka 70%!\n\n"
    txt += "15 DNEI - START\n"
    txt += "100 slov + toni\n"
    txt += "50 TJS -> 35 TJS\n\n"
    txt += "30 DNEI - STANDART\n"
    txt += "300 slov + grammatika\n"
    txt += "100 TJS -> 70 TJS\n\n"
    txt += "45 DNEI - MAKSIMUM\n"
    txt += "500 slov + HSK 1\n"
    txt += "150 TJS -> 105 TJS\n\n"
    txt += "Kakoi berom?"
    kb = []
    r1 = [InlineKeyboardButton(
        "15 dnei - 35 TJS",
        callback_data="buy_15")]
    r2 = [InlineKeyboardButton(
        "30 dnei - 70 TJS",
        callback_data="buy_30")]
    r3 = [InlineKeyboardButton(
        "45 dnei - 105 TJS",
        callback_data="buy_45")]
    r4 = [InlineKeyboardButton(
        "Svyazatsya",
        callback_data="contact")]
    r5 = [InlineKeyboardButton(
        "Nazad",
        callback_data="back_start")]
    kb.append(r1)
    kb.append(r2)
    kb.append(r3)
    kb.append(r4)
    kb.append(r5)
    await q.edit_message_text(
        txt,
        reply_markup=InlineKeyboardMarkup(kb))

async def buy(update, context):
    q = update.callback_query
    await q.answer()
    data = q.data
    if data == "buy_15":
        days = "15 dnei - START"
        price = "35 TJS"
    elif data == "buy_30":
        days = "30 dnei - STANDART"
        price = "70 TJS"
    else:
        days = "45 dnei - MAKSIMUM"
        price = "105 TJS"
    txt = "Vi vibrali: " + days + "\n\n"
    txt += "Cena: " + price + "\n\n"
    txt += "Napishi nam i otprav chek.\n"
    txt += "Karta: " + WALLET_NUMBER + "\n"
    txt += "(" + WALLET_NAME + ")"
    kb = []
    r1 = [InlineKeyboardButton(
        "Ya oplatil / Napisat",
        callback_data="contact")]
    r2 = [InlineKeyboardButton(
        "Nazad",
        callback_data="tariffs")]
    kb.append(r1)
    kb.append(r2)
    await q.edit_message_text(
        txt,
        reply_markup=InlineKeyboardMarkup(kb))

async def contact(update, context):
    q = update.callback_query
    await q.answer()
    txt = "Svyazatsya:\n\n"
    txt += "Napishi syuda: "
    txt += CONTACT_USERNAME + "\n\n"
    txt += "Mi otvechaem bistro!"
    kb = []
    r1 = [InlineKeyboardButton(
        "Napisat",
        url=CONTACT_URL)]
    r2 = [InlineKeyboardButton(
        "Nazad",
        callback_data="back_menu")]
    kb.append(r1)
    kb.append(r2)
    await q.edit_message_text(
        txt,
        reply_markup=InlineKeyboardMarkup(kb))

async def back_start(update, context):
    q = update.callback_query
    await q.answer()
    await q.edit_message_text(
        WELCOME,
        reply_markup=menu_kb())

def main():
    threading.Thread(
        target=run_flask,
        daemon=True).start()
    app = ApplicationBuilder.builder()
    app = app.token(TOKEN).build()
    app.add_handler(CommandHandler(
        "start", start))
    app.add_handler(CallbackQueryHandler(
        check_sub, pattern="^check_sub$"))
    app.add_handler(CallbackQueryHandler(
        mini_start, pattern="^mini_start$"))
    app.add_handler(CallbackQueryHandler(
        free1, pattern="^free1_"))
    app.add_handler(CallbackQueryHandler(
        free2, pattern="^free2_"))
    app.add_handler(CallbackQueryHandler(
        free3, pattern="^free3_"))
    app.add_handler(CallbackQueryHandler(
        tariffs, pattern="^tariffs$"))
    app.add_handler(CallbackQueryHandler(
        buy, pattern="^buy_"))
    app.add_handler(CallbackQueryHandler(
        about, pattern="^about$"))
    app.add_handler(CallbackQueryHandler(
        back_menu, pattern="^back_menu$"))
    app.add_handler(CallbackQueryHandler(
        back_start, pattern="^back_start$"))
    app.add_handler(CallbackQueryHandler(
        contact, pattern="^contact$"))
    app.run_polling()

if __name__ == "__main__":
    main()
