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

# ===== ДАРСҲОИ НАВ + СУРАТҲО =====
LESSONS = {
    1: {"title": "ДАРСИ 1: САЛОМ, ШИНОСОӢ", "words": "你好 nǐ hǎo - Салом, 我 wǒ - Ман, 你 nǐ - Ту, 好 hǎo - Хуб, 中国 Zhōngguó - Чин, 吗 ma - Оё", "dialog": "A: 你好! Салом! B: 你好! Салом! A: 你好吗? Чӣ хелӣ? B: 我很好, 你呢? Ман хубам, ту чӣ?", "photo": "darsi1.jpg"},
    2: {"title": "ДАРСИ 2: ТАШАККУР", "words": "谢谢 xièxie - Ташаккур, 不客气 bú kèqi - Намеарзад, 再见 zàijiàn - Хайр, 对不起 duìbuqǐ - Бубахш, 没关系 méi guānxi - Ҳеҷ гап не", "dialog": "A: 谢谢! Ташаккур! B: 不客气! Намеарзад! A: 再见! Хайр! B: 再见! Хайр!", "photo": "darsi2.jpg"},
    3: {"title": "ДАРСИ 3: НОМИ ТУ ЧИСТ?", "words": "叫 jiào - Ном доштан, 什么 shénme - Чӣ, 名字 míngzi - Ном, 我叫... - Номи ман...", "dialog": "A: 你叫什么名字? Номи ту чист? B: 我叫李明, 你呢? Номи ман Ли Мин, ту чӣ? A: 我叫安娜。 Номи ман Анна.", "photo": "darsi3.jpg"},
    4: {"title": "ДАРСИ 4: РАҚАМҲО 1-10", "words": "一 yī 1, 二 èr 2, 三 sān 3, 四 sì 4, 五 wǔ 5, 六 liù 6, 七 qī 7, 八 bā 8, 九 jiǔ 9, 十 shí 10", "dialog": "A: 你有几个苹果? Чанд себ дорӣ? B: 我有三个苹果。 Ман 3 себ дорам.", "photo": "darsi4.jpg"},
    5: {"title": "ДАРСИ 5: ОИЛА", "words": "爸爸 bàba - Падар, 妈妈 māma - Модар, 哥哥 gēge - Бародари калон, 姐姐 jiějie - Хоҳари калон, 弟弟 dìdi - Бародари хурд", "dialog": "A: 你家有几口人? Дар оилаатон чанд нафаред? B: 我家有四口人。 Дар оилаи мо 4 нафар аст.", "photo": "darsi5.jpg"},
    6: {"title": "ДАРСИ 6: ХӮРОК", "words": "水 shuǐ - Об, 米饭 mǐfàn - Биринҷ, 面条 miàntiáo - Лағмон, 茶 chá - Чой, 好吃 hǎochī - Бомаза", "dialog": "A: 你想吃什么? Чӣ хӯрдан мехоҳӣ? B: 我想吃面条。 Ман лағмон хӯрдан мехоҳам.", "photo": "darsi6.jpg"},
    7: {"title": "ДАРСИ 7: ВАҚТ", "words": "今天 jīntiān - Имрӯз, 明天 míngtiān - Фардо, 昨天 zuótiān - Дирӯз, 现在 xiànzài - Ҳозир, 几点 jǐ diǎn - Соати чанд", "dialog": "A: 现在几点? Ҳозир соати чанд аст? B: 现在三点。 Ҳозир соати 3 аст.", "photo": "darsi7.jpg"},
    8: {"title": "ДАРСИ 8: ДАР БОЗОР", "words": "多少 duōshao - Чанд пул, 钱 qián - Пул, 贵 guì - Қиммат, 便宜 piányi - Арзон, 买 mǎi - Харидан", "dialog": "A: 这个多少钱? Ин чанд пул? B: 十块钱。 10 сомон. A: 太贵了! Хеле қиммат! B: 好, 八块。 Хуб, 8 сомон.", "photo": "darsi8.jpg"},
    9: {"title": "ДАРСИ 9: ҲАВО", "words": "天气 tiānqì - Ҳаво, 热 rè - Гарм, 冷 lěng - Хунук, 下雨 xià yǔ - Борон меборад, 晴天 qíngtiān - Офтобӣ", "dialog": "A: 今天天气怎么样? Имрӯз ҳаво чӣ хел аст? B: 今天很热。 Имрӯз хеле гарм аст.", "photo": "darsi9.jpg"},
    10: {"title": "ДАРСИ 10: ХОНАИ МАН", "words": "家 jiā - Хона, 房间 fángjiān - Ҳуҷра, 桌子 zhuōzi - Миз, 椅子 yǐzi - Курсӣ, 大 dà - Калон, 小 xiǎo - Хурд", "dialog": "A: 你的家大吗? Хонаи ту калон аст? B: 我的家不大, 但是很舒服。 Хонаи ман калон нест, аммо хеле бароҳат аст.", "photo": "darsi10.jpg"},
    11: {"title": "ДАРСИ 11: БОҒ", "words": "公园 gōngyuán - Боғ, 山 shān - Кӯҳ, 水 shuǐ - Об, 花 huā - Гул, 树 shù - Дарахт, 漂亮 piàoliang - Зебо", "dialog": "A: 公园里有什么? Дар боғ чӣ ҳаст? B: 公园里有山, 有水, 有花。 Дар боғ кӯҳ ҳаст, об ҳаст, гул ҳаст. A: 真漂亮! Чӣ қадар зебо!", "photo": "darsi11.jpg"},
    12: {"title": "ДАРСИ 12: ДОНИШГОҲ", "words": "老师 lǎoshī - Муаллим, 学生 xuésheng - Донишҷӯ, 学习 xuéxí - Омӯхтан, 学校 xuéxiào - Мактаб, 课 kè - Дарс", "dialog": "A: 你是学生吗? Ту донишҷӯ ҳастӣ? B: 是, 我是学生。 Бале, ман донишҷӯ ҳастам.", "photo": "darsi12.jpg"},
    13: {"title": "ДАРСИ 13: САФАР", "words": "去 qù - Рафтан, 来 lái - Омадан, 飞机 fēijī - Ҳавопаймо, 火车 huǒchē - Қатора, 哪里 nǎlǐ - Куҷо", "dialog": "A: 你去哪里? Ту ба куҷо меравӣ? B: 我去北京。 Ман ба Пекин меравам.", "photo": "darsi13.jpg"},
    14: {"title": "ДАРСИ 14: САЛОМАТӢ", "words": "身体 shēntǐ - Бадан, 健康 jiànkāng - Солим, 生病 shēngbìng - Бемор шудан, 医生 yīshēng - Духтур, 药 yào - Дору", "dialog": "A: 你怎么了? Туро чӣ шуд? B: 我生病了。 Ман бемор шудам.", "photo": "darsi14.jpg"},
    15: {"title": "ДАРСИ 15: ИМТИҲОНИ HSK 1", "words": "Такрор: ҳамаи 150 калима аз 14 рӯз + Имтиҳони озмоишии HSK 1", "dialog": "A: 你好! Салом! B: 你好! Салом! 你叫什么? Номи ту чист? A: 我叫... Ман... ҳастам. 我是塔吉克斯坦人. Ман тоҷикистонӣ ҳастам.", "photo": "darsi15.jpg"},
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
    text = ("👋 Привет! Чтобы пользоваться этим ботом,\nсначала подпишись на наши каналы 👇\n\n1️⃣ Telegram: @chinesecademy\n2️⃣ Instagram: @777ccc____\n\nПодписался? Жми кнопку «Я подписался»")
    await update.message.reply_text(text, reply_markup=subscribe_keyboard())

async def check_sub(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    user_id = q.from_user.id
    try:
        member = await context.bot.get_chat_member(CHANNEL_ID, user_id)
        if member.status in ["left", "kicked"]:
            await q.edit_message_text("❌ Ты ещё не подписался на Telegram-канал!\n\nПодпишись и нажми ещё раз 👇", reply_markup=subscribe_keyboard())
            return
    except Exception:
        pass
    await q.edit_message_text(WELCOME, reply_markup=main_menu_keyboard())

async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    text = ("📚 Как проходит курс?\n\n• 15 дней, каждый день - 1 урок + 1 картинка\n• Каждый урок = 10 заданий (около 30 минут)\n• Слова + тоны + диалоги + грамматика + тест\n• Проверка домашки каждый день\n• В конце - пробный HSK 1 и сертификат\n\nКаждый день - новая картинка и новые слова!")
    kb = [[InlineKeyboardButton("⬅️ Назад", callback_data="back_menu")],[InlineKeyboardButton("💰 Хочу учиться", callback_data="tariffs")],[InlineKeyboardButton("✉️ Связаться", url=CONTACT_URL)]]
    await q.edit_message_text(text, reply_markup=InlineKeyboardMarkup(kb))

async def back_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    await q.edit_message_text(WELCOME, reply_markup=main_menu_keyboard())

async def mini_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    text = ("📖 Бесплатный урок. Задание 1/3: Угадай звук 👂\n\nВ китайском b и p - разные звуки!\n爸爸 baba - папа\nВопрос: первый звук в слове 爸爸 - это b или p?")
    kb = [[InlineKeyboardButton("b - как в «ба»", callback_data="free1_b")],[InlineKeyboardButton("p - как в «па»", callback_data="free1_p")]]
    await q.edit_message_text(text, reply_markup=InlineKeyboardMarkup(kb))

async def free1(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    res = "✅ Правильно! baba - папа." if q.data == "free1_b" else "Почти! Это baba - папа. Звук b мягче."
    text = (f"{res}\n\n📖 Задание 2/3: Тоны 🎵\n\nmā (1-й тон) - мама\nmǎ (3-й тон) - лошадь\n\nЕсли я сказал māma - это «мама» или «лошадь»?")
    kb = [[InlineKeyboardButton("Мама ❤️", callback_data="free2_mama")],[InlineKeyboardButton("Лошадь 🐴", callback_data="free2_horse")]]
    await q.edit_message_text(text, reply_markup=InlineKeyboardMarkup(kb))

async def free2(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    res = "✅ Точно! māma - мама!" if q.data == "free2_mama" else "Ха-ха, нет 😅 māma - это мама."
    text = (f"{res}\n\n📖 Задание 3/3: Скажи по-китайски 🗣️\n\nКак сказать «Спасибо» по-китайски?\nВыбери правильный вариант:")
    kb = [[InlineKeyboardButton("谢谢 xièxie", callback_data="free3_ok")],[InlineKeyboardButton("你好 nǐ hǎo", callback_data="free3_no")],[InlineKeyboardButton("再见 zàijiàn", callback_data="free3_no2")]]
    await q.edit_message_text(text, reply_markup=InlineKeyboardMarkup(kb))

async def free3(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    res = "✅ Правильно! 谢谢 - спасибо!" if q.data == "free3_ok" else "Нет, это не то. Правильно: 谢谢 xièxie - спасибо!"
    text = (f"{res}\n\n🎉 Ты прошёл бесплатный урок!\n\nТы уже отличил b от p, понял тоны и выучил «спасибо».\nА что будет через 15 дней с нами? 👀\n\nВ полном курсе каждый день - 10 заданий + картинка!")
    kb = [[InlineKeyboardButton("💰 Хочу учиться - Цены", callback_data="tariffs")],[InlineKeyboardButton("✉️ Связаться", url=CONTACT_URL)]]
    await q.edit_message_text(text, reply_markup=InlineKeyboardMarkup(kb))

async def tariffs(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    text = ("🔥 Для ВАС скидка 70%! Вы платите только 70% цены!\n\n🇨🇳 15 ДНЕЙ - СТАРТ\n• Урок 1-5 + картинки\n• 100 слов + тоны + база\n50 TJS → 💵 35 TJS\n\n⭐ 30 ДНЕЙ - СТАНДАРТ (выбирают чаще всего)\n• Всё из СТАРТ + Урок 6-10 + картинки\n• 300 слов + грамматика + диалоги\n100 TJS → 💵 70 TJS\n\n🚀 45 ДНЕЙ - МАКСИМУМ\n• Всё из СТАНДАРТ + Урок 11-15 + картинки\n• 500 слов + HSK 1 полностью\n150 TJS → 💵 105 TJS\n\nКакой берём?")
    kb = [[InlineKeyboardButton("🇨🇳 15 дней - 35 TJS", callback_data="buy_15")],[InlineKeyboardButton("⭐ 30 дней - 70 TJS", callback_data="buy_30")],[InlineKeyboardButton("🚀 45 дней - 105 TJS", callback_data="buy_45")],[InlineKeyboardButton("✉️ Связаться", url=CONTACT_URL)],[InlineKeyboardButton("⬅️ Назад", callback_data="back_menu")]]
    await q.edit_message_text(text, reply_markup=InlineKeyboardMarkup(kb))

async def buy(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    plans = {"buy_15": ("СТАРТ - 15 дней", "35 TJS"),"buy_30": ("СТАНДАРТ - 30 дней", "70 TJS"),"buy_45": ("МАКСИМУМ - 45 дней", "105 TJS")}
    name, price = plans[q.data]
    user_id = q.from_user.id
    text = (f"Отличный выбор! Ты выбрал: {name} 🎉\nК оплате: {price}\n\nОплати на кошелёк:\n💳 {WALLET_NUMBER}\n👤 {WALLET_NAME}\n\nПосле оплаты пришли скрин чека + свой ID в директ 👇\n👉 {CONTACT_USERNAME}\nТвой ID: {user_id}\n\nНапиши в директ: «Оплатил» + скрин + этот ID — и мы сразу откроем доступ!")
    kb = [[InlineKeyboardButton("✉️ Отправить чек - Связаться", url=CONTACT_URL)],[InlineKeyboardButton("📚 Начать День 1 (демо - бесплатно)", callback_data="day_1")],[InlineKeyboardButton("⬅️ К ценам", callback_data="tariffs")]]
    await q.edit_message_text(text, reply_markup=InlineKeyboardMarkup(kb))

async def id_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"Твой ID: {update.message.from_user.id}\n\nПерешли этот ID + скрин чека сюда: {CONTACT_USERNAME}")

async def grant_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.from_user.id != ADMIN_ID:
        await update.message.reply_text("❌ Ты не админ!")
        return
    try:
        user_id = int(context.args[0])
        PAID_USERS.add(user_id)
        save_paid()
        await update.message.reply_text(f"✅ Доступ открыт для {user_id}!\nТеперь он может проходить все 15 дней.")
        await context.bot.send_message(chat_id=user_id, text="🎉 Оплата подтверждена! Тебе открыт весь курс 15 дней! Жми /start и начинай День 1!")
    except (IndexError, ValueError):
        await update.message.reply_text("Пиши так: /grant 123456789")
    except Exception as e:
        await update.message.reply_text(f"Не удалось выдать доступ: {e}")

async def revoke_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.from_user.id != ADMIN_ID:
        await update.message.reply_text("❌ Ты не админ!")
        return
    try:
        user_id = int(context.args[0])
        PAID_USERS.discard(user_id)
        save_paid()
        await update.message.reply_text(f"🚫 Доступ закрыт для {user_id}")
    except (IndexError, ValueError):
        await update.message.reply_text("Пиши так: /revoke 123456789")

def day_task_text(day, task):
    lesson = LESSONS[day]
    tasks = [
        f"📖 {lesson['title']}\n\nЗадание 1/10: Новые слова 📝\n\n{lesson['words']}\n\nПрочитай 3 раза вслух. Готов?",
        "Задание 2/10: Тоны 🎵\n\nПовтори за мной:\nMā - мама, Mǎ - лошадь\nNǐ hǎo - привет\n\nКакой тон в слове 好? 3-й или 1-й?",
        f"Задание 3/10: Диалог 💬\n\n{lesson['dialog']}\n\nПрочитай диалог вслух 2 раза.",
        "Задание 4/10: Переведи ✍️\n\nПереведи: «Привет, как тебя зовут?»\nПодсказка: используй слова из этого урока.",
        "Задание 5/10: Грамматика 📐\n\nВ китайском нет «быть» как в русском.\n我是学生 - Я студент.\nСоставь: «Я - ...» про себя.",
        "Задание 6/10: Аудирование 👂\n\nПредставь: ты слышишь «xièxie».\nЧто это значит? Ответь в уме, потом проверь.",
        f"Задание 7/10: Чтение 📖\n\nПрочитай и переведи:\n{lesson['dialog']}",
        "Задание 8/10: Говорение 🗣️\n\nЗапиши голосовое (себе) - расскажи про себя на китайском из слов этого дня.",
        "Задание 9/10: Иероглифы ✏️\n\nНапиши 5 раз иероглиф из этого урока.\nНапример: 你, 好, 我, 谢, 中",
        f"Задание 10/10: Мини-тест ✅\n\nТы сегодня выучил:\n{lesson['words']}\n\nТы молодец! Завтра - новый урок, новые слова!",
    ]
    return tasks[task - 1]

# ===== ЭТО ГЛАВНОЕ - ОТПРАВКА ФОТО =====
async def day_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    day = int(q.data.split("_")[1])
    user_id = q.from_user.id

    # День 1 - бесплатно всем, остальные - только оплатившим
    if day > 1 and user_id not in PAID_USERS and user_id != ADMIN_ID:
        text = (f"🔒 День {day} закрыт!\n\nЭто платный урок. День 1 ты можешь пройти бесплатно, а дальше - только после оплаты.\n\nТвой ID: {user_id}\nОплати и пришли чек + ID сюда 👇")
        kb = [[InlineKeyboardButton("💰 Купить курс", callback_data="tariffs")],[InlineKeyboardButton("✉️ Связаться", url=CONTACT_URL)]]
        await q.edit_message_text(text, reply_markup=InlineKeyboardMarkup(kb))
        return

    context.user_data["day"] = day
    context.user_data["task"] = 1
    lesson = LESSONS[day]
    kb = [[InlineKeyboardButton("➡️ Дальше", callback_data="day_next")]]

    # Пытаемся отправить фото, если фото нет - отправляем только текст
    photo_path = lesson.get("photo")
    try:
        if photo_path and os.path.exists(photo_path):
            await q.message.reply_photo(
                photo=open(photo_path, "rb"),
                caption=day_task_text(day, 1),
                reply_markup=InlineKeyboardMarkup(kb)
            )
        else:
            await q.message.reply_text(day_task_text(day, 1), reply_markup=InlineKeyboardMarkup(kb))
    except Exception:
        await q.message.reply_text(day_task_text(day, 1), reply_markup=InlineKeyboardMarkup(kb))

async def day_next(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    day = context.user_data.get("day", 1)
    task = context.user_data.get("task", 1) + 1
    context.user_data["task"] = task
    if task > 10:
        next_day = day + 1
        if next_day > 15:
            await q.edit_message_text("🏆 Ты прошёл все 15 дней! Ты герой! Пришли нам «Готово» и получи сертификат!", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("✉️ Связаться", url=CONTACT_URL)]]))
            return
        kb = [[InlineKeyboardButton(f"➡️ Перейти к Дню {next_day}", callback_data=f"day_{next_day}")]]
        await q.edit_message_text(f"🎉 День {day} пройден!\n\nЗавтра тебя ждёт: {LESSONS[next_day]['title']}", reply_markup=InlineKeyboardMarkup(kb))
        return
    kb = [[InlineKeyboardButton("➡️ Дальше", callback_data="day_next")]]
    await q.edit_message_text(day_task_text(day, task), reply_markup=InlineKeyboardMarkup(kb))

def main():
    if not TOKEN:
        raise RuntimeError("Не задан BOT_TOKEN. Добавь BOT_TOKEN в Environment Variables Render.")
    threading.Thread(target=run_flask, daemon=True).start()
    app_telegram = ApplicationBuilder().token(TOKEN).build()
    app_telegram.add_handler(CommandHandler("start", start))
    app_telegram.add_handler(CommandHandler("id", id_command))
    app_telegram.add_handler(CommandHandler("grant", grant_command))
    app_telegram.add_handler(CommandHandler("revoke", revoke_command))
    app_telegram.add_handler(CallbackQueryHandler(check_sub, pattern=r"^check_sub$"))
    app_telegram.add_handler(CallbackQueryHandler(back_menu, pattern=r"^back_menu$"))
    app_telegram.add_handler(CallbackQueryHandler(about, pattern=r"^about$"))
    app_telegram.add_handler(CallbackQueryHandler(mini_start, pattern=r"^mini_start$"))
    app_telegram.add_handler(CallbackQueryHandler(free1, pattern=r"^free1_"))
    app_telegram.add_handler(CallbackQueryHandler(free2, pattern=r"^free2_"))
    app_telegram.add_handler(CallbackQueryHandler(free3, pattern=r"^free3_"))
    app_telegram.add_handler(CallbackQueryHandler(tariffs, pattern=r"^tariffs$"))
    app_telegram.add_handler(CallbackQueryHandler(buy, pattern=r"^buy_"))
    app_telegram.add_handler(CallbackQueryHandler(day_start, pattern=r"^day_[0-9]+$"))
    app_telegram.add_handler(CallbackQueryHandler(day_next, pattern=r"^day_next$"))
    print("Bot started...")
    app_telegram.run_polling()

if __name__ == "__main__":
    main()
