import os
import threading

from flask import Flask
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

TOKEN = os.environ.get("BOT_TOKEN")
CHANNEL_ID = "@chinesecademy"
INSTAGRAM_URL = "https://www.instagram.com/777ccc____"
TELEGRAM_URL = "https://t.me/chinesecademy"

CONTACT_USERNAME = "@wamsovv7"
CONTACT_URL = "https://t.me/wamsovv7"

WALLET_NUMBER = "ВСТАВЬ_СЮДА_НОМЕР_КОШЕЛЬКА"
WALLET_NAME = "ВСТАВЬ_СЮДА_ИМЯ"

ADMIN_ID = int(os.environ.get("ADMIN_ID", "0"))

PAID_USERS = set()
try:
    if os.path.exists("paid_users.txt"):
        with open("paid_users.txt", "r", encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    PAID_USERS.add(int(line.strip()))
except (OSError, ValueError):
    pass

def save_paid():
    with open("paid_users.txt", "w", encoding="utf-8") as f:
        for uid in PAID_USERS:
            f.write(f"{uid}\n")

web_app = Flask(__name__)

@web_app.route("/")
def home():
    return "Bot is alive!"

def run_flask():
    port = int(os.environ.get("PORT", 10000))
    web_app.run(host="0.0.0.0", port=port)

WELCOME = (
    "🇨🇳 你好! Привет!\n\n"
    "Добро пожаловать в Chinese Academy_TJ ✨\n\n"
    "Я не буду сразу просить деньги.\n"
    "Сначала — попробуй китайский на вкус 😋\n\n"
    "Я приготовил тебе БЕСПЛАТНЫЙ мини-урок из 3 больших заданий.\n"
    "Это всего 5 минут, но после него ты уже сможешь отличить звуки китайского!\n\n"
    "Готов?"
)

LESSONS = {
    1: {
        "title": "ДАРСИ 1: САЛОМ, ШИНОСОӢ",
        "words": "你好 nǐ hǎo - Салом, 我 wǒ - Ман, 你 nǐ - Ту, 好 hǎo - Хуб, 中国 Zhōngguó - Чин, 吗 ma - Оё",
        "dialog": "A: 你好! Салом! B: 你好! Салом! A: 你好吗? Чӣ хелӣ? B: 我很好, 你呢? Ман хубам, ту чӣ?",
    },
    2: {
        "title": "ДАРСИ 2: ТАШАККУР",
        "words": "谢谢 xièxie - Ташаккур, 不客气 bú kèqi - Намеарзад, 再见 zàijiàn - Хайр, 对不起 duìbuqǐ - Бубахш, 没关系 méi guānxi - Ҳеҷ гап не",
        "dialog": "A: 谢谢! Ташаккур! B: 不客气! Намеарзад! A: 再见! Хайр! B: 再见! Хайр!",
    },
    3: {
        "title": "ДАРСИ 3: НОМИ ТУ ЧИСТ?",
        "words": "叫 jiào - Ном доштан, 什么 shénme - Чӣ, 名字 míngzi - Ном, 我叫... - Номи ман...",
        "dialog": "A: 你叫什么名字? Номи ту чист? B: 我叫李明, 你呢? Номи ман Ли Мин, ту чӣ? A: 我叫安娜。 Номи ман Анна.",
    },
    4: {
        "title": "ДАРСИ 4: РАҚАМҲО 1-10",
        "words": "一 yī 1, 二 èr 2, 三 sān 3, 四 sì 4, 五 wǔ 5, 六 liù 6, 七 qī 7, 八 bā 8, 九 jiǔ 9, 十 shí 10",
        "dialog": "A: 你有几个苹果? Чанд себ дорӣ? B: 我有三个苹果。 Ман 3 себ дорам.",
    },
    5: {
        "title": "ДАРСИ 5: ОИЛА",
        "words": "爸爸 bàba - Падар, 妈妈 māma - Модар, 哥哥 gēge - Бародари калон, 姐姐 jiějie - Хоҳари калон, 弟弟 dìdi - Бародари хурд",
        "dialog": "A: 你家有几口人? Дар оилаатон чанд нафаред? B: 我家有四口人。 Дар оилаи мо 4 нафар аст.",
    },
    6: {
        "title": "ДАРСИ 6: ХӮРОК",
        "words": "水 shuǐ - Об, 米饭 mǐfàn - Биринҷ, 面条 miàntiáo - Лағмон, 茶 chá - Чой, 好吃 hǎochī - Бомаза",
        "dialog": "A: 你想吃什么? Чӣ хӯрдан мехоҳӣ? B: 我想吃面条。 Ман лағмон хӯрдан мехоҳам.",
    },
    7: {
        "title": "ДАРСИ 7: ВАҚТ",
        "words": "今天 jīntiān - Имрӯз, 明天 míngtiān - Фардо, 昨天 zuótiān - Дирӯз, 现在 xiànzài - Ҳозир, 几点 jǐ diǎn - Соати чанд",
        "dialog": "A: 现在几点? Ҳозир соати чанд аст? B: 现在三点。 Ҳозир соати 3 аст.",
    },
    8: {
        "title": "ДАРСИ 8: ДАР БОЗОР",
        "words": "多少 duōshao - Чанд пул, 钱 qián - Пул, 贵 guì - Қиммат, 便宜 piányi - Арзон, 买 mǎi - Харидан",
        "dialog": "A: 这个多少钱? Ин чанд пул? B: 十块钱。 10 сомон. A: 太贵了! Хеле қиммат! B: 好, 八块。 Хуб, 8 сомон.",
    },
    9: {
        "title": "ДАРСИ 9: ҲАВО",
        "words": "天气 tiānqì - Ҳаво, 热 rè - Гарм, 冷 lěng - Хунук, 下雨 xià yǔ - Борон меборад, 晴天 qíngtiān - Офтобӣ",
        "dialog": "A: 今天天气怎么样? Имрӯз ҳаво чӣ хел аст? B: 今天很热。 Имрӯз хеле гарм аст.",
    },
    10: {
        "title": "ДАРСИ 10: ХОНАИ МАН",
        "words": "家 jiā - Хона, 房间 fángjiān - Ҳуҷра, 桌子 zhuōzi - Миз, 椅子 yǐzi - Курсӣ, 大 dà - Калон, 小 xiǎo - Хурд",
        "dialog": "A: 你的家大吗? Хонаи ту калон аст? B: 我的家不大, 但是很舒服。 Хонаи ман калон нест, аммо хеле бароҳат аст.",
    },
    11: {
        "title": "ДАРСИ 11: БОҒ",
        "words": "公园 gōngyuán - Боғ, 山 shān - Кӯҳ, 水 shuǐ - Об, 花 huā - Гул, 树 shù - Дарахт, 漂亮 piàoliang - Зебо",
        "dialog": "A: 公园里有什么? Дар боғ чӣ ҳаст? B: 公园里有山, 有水, 有花。 Дар боғ кӯҳ ҳаст, об ҳаст, гул ҳаст. A: 真漂亮! Чӣ қадар зебо!",
    },
    12: {
        "title": "ДАРСИ 12: ДОНИШГОҲ",
        "words": "老师 lǎoshī - Муаллим, 学生 xuésheng - Донишҷӯ, 学习 xuéxí - Омӯхтан, 学校 xuéxiào - Мактаб, 课 kè - Дарс",
        "dialog": "A: 你是学生吗? Ту донишҷӯ ҳастӣ? B: 是, 我是学生。 Бале, ман донишҷӯ ҳастам.",
    },
    13: {
        "title": "ДАРСИ 13: САФАР",
        "words": "去 qù - Рафтан, 来 lái - Омадан, 飞机 fēijī - Ҳавопаймо, 火车 huǒchē - Қатора, 哪里 nǎlǐ - Куҷо",
        "dialog": "A: 你去哪里? Ту ба куҷо меравӣ? B: 我去北京。 Ман ба Пекин меравам.",
    },
    14: {
        "title": "ДАРСИ 14: САЛОМАТӢ",
        "words": "身体 shēntǐ - Бадан, 健康 jiànkāng - Солим, 生病 shēngbìng - Бемор шудан, 医生 yīshēng - Духтур, 药 yào - Дору",
        "dialog": "A: 你怎么了? Туро чӣ шуд? B: 我生病了。 Ман бемор шудам.",
    },
    15: {
        "title": "ДАРСИ 15: ИМТИҲОНИ HSK 1",
        "words": "Такрор: ҳамаи 150 калима аз 14 рӯз + Имтиҳони озмоишии HSK 1",
        "dialog": "A: 你好! Салом! B: 你好! Салом! 你叫什么? Номи ту чист? A: 我叫... Ман... ҳастам. 我是塔吉克斯坦人. Ман тоҷикистонӣ ҳастам.",
    },
}

def subscribe_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("📢 Подписаться на Telegram", url=TELEGRAM_URL)],
        [InlineKeyboardButton("📸 Подписаться на Instagram", url=INSTAGRAM_URL)],
        [InlineKeyboardButton("✅ Я подписался!", callback_data="check_sub")],
    ])

def main_menu_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🚀 Начать бесплатный урок (3 задания)", callback_data="mini_start")],
        [InlineKeyboardButton("💰 Хочу учиться - Цены", callback_data="tariffs")],
        [InlineKeyboardButton("📚 Как проходит курс?", callback_data="about")],
        [InlineKeyboardButton("✉️ Связаться", url=CONTACT_URL)],
    ])

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "👋 Привет! Чтобы пользоваться этим ботом,\n"
        "сначала подпишись на наши каналы 👇\n\n"
        "1️⃣ Telegram: @chinesecademy\n"
        "2️⃣ Instagram: @777ccc____\n\n"
        "Подписался? Жми кнопку «Я подписался»"
    )
    await update.message.reply_text(text, reply_markup=subscribe_keyboard())

async def check_sub(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    user_id = q.from_user.id
    try:
        member = await context.bot.get_chat_member(CHANNEL_ID, user_id)
        if member.status in ["left", "kicked"]:
            await q.edit_message_text(
                "❌ Ты ещё не подписался на Telegram-канал!\n\n"
                "Подпишись и нажми ещё раз 👇",
                reply_markup=subscribe_keyboard(),
            )
            return
    except Exception:
        pass
    await q.edit_message_text(WELCOME, reply_markup=main_menu_keyboard())

async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    text = (
        "📚 Как проходит курс?\n\n"
        "• 15 дней, каждый день - 1 урок\n"
        "• Каждый урок = 10 больших заданий (около 30 минут)\n"
        "• Слова + тоны + диалоги + грамматика + тест\n"
        "• Проверка домашки каждый день\n"
        "• В конце - пробный HSK 1 и сертификат\n\n"
        "Каждый день НЕ похож на другой - новые слова и диалоги!"
    )
    kb = [
        [InlineKeyboardButton("⬅️ Назад", callback_data="back_menu")],
        [InlineKeyboardButton("💰 Хочу учиться", callback_data="tariffs")],
        [InlineKeyboardButton("✉️ Связаться", url=CONTACT_URL)],
    ]
    await q.edit_message_text(text, reply_markup=InlineKeyboardMarkup(kb))

async def back_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    await q.edit_message_text(WELCOME, reply_markup=main_menu_keyboard())

async def mini_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    text = (
        "📖 Бесплатный урок. Задание 1/3: Угадай звук 👂\n\n"
        "В китайском b и p - разные звуки!\n"
        "爸爸 baba - папа\n"
        "Вопрос: первый звук в слове 爸爸 - это b или p?"
    )
    kb = [
        [InlineKeyboardButton("b - как в «ба»", callback_data="free1_b")],
        [InlineKeyboardButton("p - как в «па»", callback_data="free1_p")],
    ]
    await q.edit_message_text(text, reply_markup=InlineKeyboardMarkup(kb))

async def free1(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    res = (
        "✅ Правильно! baba - папа."
        if q.data == "free1_b"
        else "Почти! Это baba - папа. Звук b мягче."
    )
    text = (
        f"{res}\n\n📖 Задание 2/3: Тоны 🎵\n\n"
        "mā (1-й тон) - мама\nmǎ (3-й тон) - лошадь\n\n"
        "Если я сказал māma - это «мама» или «лошадь»?"
    )
    kb = [
        [InlineKeyboardButton("Мама ❤️", callback_data="free2_mama")],
        [InlineKeyboardButton("Лошадь 🐴", callback_data="free2_horse")],
    ]
    await q.edit_message_text(text, reply_markup=InlineKeyboardMarkup(kb))

async def free2(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    res = (
        "✅ Точно! māma - мама!"
        if q.data == "free2_mama"
        else "Ха-ха, нет 😅 māma - это мама."
    )
    text = (
        f"{res}\n\n📖 Задание 3/3: Скажи по-китайски 🗣️\n\n"
        "Как сказать «Спасибо» по-китайски?\n"
        "Выбери правильный вариант:"
    )
    kb = [
        [InlineKeyboardButton("谢谢 xièxie", callback_data="free3_ok")],
        [InlineKeyboardButton("你好 nǐ hǎo", callback_data="free3_no")],
        [InlineKeyboardButton("再见 zàijiàn", callback_data="free3_no2")],
    ]
    await q.edit_message_text(text, reply_markup=InlineKeyboardMarkup(kb))

async def free3(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    res = (
        "✅ Правильно! 谢谢 - спасибо!"
        if q.data == "free3_ok"
        else "Нет, это не то. Правильно: 谢谢 xièxie - спасибо!"
    )
    text = (
        f"{res}\n\n🎉 Ты прошёл бесплатный урок!\n\n"
        "Ты уже отличил b от p, понял тоны и выучил «спасибо».\n"
        "А что будет через 15 дней с нами? 👀\n\n"
        "В полном курсе каждый день - 10 заданий на 30 минут!"
    )
    kb = [
        [InlineKeyboardButton("💰 Хочу учиться - Цены", callback_data="tariffs")],
        [InlineKeyboardButton("✉️ Связаться", url=CONTACT_URL)],
    ]
    await q.edit_message_text(text, reply_markup=InlineKeyboardMarkup(kb))

async def tariffs(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    text = (
        "🔥 Для ВАС скидка 70%! Вы платите только 70% цены!\n\n"
        "🇨🇳 15 ДНЕЙ - СТАРТ\n"
        "• Урок 1-5\n"
        "• 100 слов + тоны + база\n"
        "50 TJS → 💵 35 TJS\n\n"
        "⭐ 30 ДНЕЙ - СТАНДАРТ (выбирают чаще всего)\n"
        "• Всё из СТАРТ + Урок 6-10\n"
        "• 300 слов + грамматика + диалоги\n"
        "100 TJS → 💵 70 TJS\n\n"
        "🚀 45 ДНЕЙ - МАКСИМУМ\n"
        "• Всё из СТАНДАРТ + Урок 11-15\n"
        "• 500 слов + HSK 1 полностью\n"
        "150 TJS → 💵 105 TJS\n\n"
        "Какой берём?"
    )
        kb = [
        [InlineKeyboardButton("🇨🇳 15 дней - 35 TJS", callback_data="buy_15")],
        [InlineKeyboardButton("⭐ 30 дней - 70 TJS", callback_data="buy_30")],
        [InlineKeyboardButton("🚀 45 дней - 105 TJS", callback_data="buy_45")],
        [InlineKeyboardButton("✉️ Связаться", callback_data="contact")],
        [InlineKeyboardButton("⬅️ Назад", callback_data="back_start")]
    ]
    await q.edit_message_text(text, reply_markup=InlineKeyboardMarkup(kb))

async def buy(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    data = q.data
    if data == "buy_15":
        days, price = "15 дней - СТАРТ", "35 TJS"
    elif data == "buy_30":
        days, price = "30 дней - СТАНДАРТ", "70 TJS"
    else:
        days, price = "45 дней - МАКСИМУМ", "105 TJS"
    text = (
        f"Вы выбрали: {days}\n\n"
        f"Цена: {price}\n\n"
        f"Для оплаты напишите нам и отправьте скрин чека.\n"
        f"Карта: {WALLET}\n\n"
        f"После оплаты вам откроют полный доступ!"
    )
    kb = [
        [InlineKeyboardButton("✉️ Я оплатил / Написать", callback_data="contact")],
        [InlineKeyboardButton("⬅️ Назад", callback_data="tariffs")]
    ]
    await q.edit_message_text(text, reply_markup=InlineKeyboardMarkup(kb))

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(show_lessons, pattern="^lessons$"))
    app.add_handler(CallbackQueryHandler(lesson_detail, pattern="^lesson_"))
    app.add_handler(CallbackQueryHandler(tariffs, pattern="^tariffs$"))
    app.add_handler(CallbackQueryHandler(buy, pattern="^buy_"))
    app.add_handler(CallbackQueryHandler(start, pattern="^back_start$"))
    app.add_handler(CallbackQueryHandler(contact, pattern="^contact$"))
    app.run_webhook(
        listen="0.0.0.0",
        port=PORT,
        url_path=TOKEN,
        webhook_url=f"{WEBHOOK_URL}/{TOKEN}"
    )

if __name__ == "__main__":
    main()
