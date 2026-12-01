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

# ===== АДМИН И ОПЛАТИВШИЕ =====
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


# ===== FLASK ДЛЯ RENDER =====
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
        "title": "День 1: 你好! Приветствие",
        "words": "你好 nǐ hǎo - привет, 我 wǒ - я, 你 nǐ - ты, 好 hǎo - хорошо, 中国 Zhōngguó - Китай, 吗 ma - вопросительная частица",
        "dialog": "A: 你好! B: 你好! A: 你好吗? B: 我很好, 你呢?",
    },
    2: {
        "title": "День 2: 谢谢! Спасибо",
        "words": "谢谢 xièxie - спасибо, 不客气 bú kèqi - пожалуйста, 再见 zàijiàn - пока, 对不起 duìbuqǐ - извини, 没关系 méi guānxi - ничего",
        "dialog": "A: 谢谢! B: 不客气! A: 再见! B: 再见!",
    },
    3: {
        "title": "День 3: 你叫什么? Как тебя зовут?",
        "words": "叫 jiào - звать, 什么 shénme - что, 名字 míngzi - имя, 我叫... - меня зовут...",
        "dialog": "A: 你叫什么名字? B: 我叫李明, 你呢? A: 我叫安娜。",
    },
    4: {
        "title": "День 4: Цифры 1-10",
        "words": "一 yī 1, 二 èr 2, 三 sān 3, 四 sì 4, 五 wǔ 5, 六 liù 6, 七 qī 7, 八 bā 8, 九 jiǔ 9, 十 shí 10",
        "dialog": "A: 你有几个苹果? B: 我有三个苹果。",
    },
    5: {
        "title": "День 5: Семья",
        "words": "爸爸 bàba - папа, 妈妈 māma - мама, 哥哥 gēge - старший брат, 姐姐 jiějie - старшая сестра, 弟弟 dìdi - младший брат",
        "dialog": "A: 你家有几口人? B: 我家有四口人。",
    },
    6: {
        "title": "День 6: Еда и напитки",
        "words": "水 shuǐ - вода, 米饭 mǐfàn - рис, 面条 miàntiáo - лапша, 茶 chá - чай, 好吃 hǎochī - вкусно",
        "dialog": "A: 你想吃什么? B: 我想吃面条。",
    },
    7: {
        "title": "День 7: Время и дни",
        "words": "今天 jīntiān - сегодня, 明天 míngtiān - завтра, 昨天 zuótiān - вчера, 现在 xiànzài - сейчас, 几点 jǐ diǎn - во сколько",
        "dialog": "A: 现在几点? B: 现在三点。",
    },
    8: {
        "title": "День 8: В магазине",
        "words": "多少 duōshao - сколько, 钱 qián - деньги, 贵 guì - дорого, 便宜 piányi - дёшево, 买 mǎi - покупать",
        "dialog": "A: 这个多少钱? B: 十块钱。 A: 太贵了! B: 好, 八块。",
    },
    9: {
        "title": "День 9: Погода",
        "words": "天气 tiānqì - погода, 热 rè - жарко, 冷 lěng - холодно, 下雨 xià yǔ - идёт дождь, 晴天 qíngtiān - солнечно",
        "dialog": "A: 今天天气怎么样? B: 今天很热。",
    },
    10: {
        "title": "День 10: Мой дом",
        "words": "家 jiā - дом, 房间 fángjiān - комната, 桌子 zhuōzi - стол, 椅子 yǐzi - стул, 大 dà - большой, 小 xiǎo - маленький",
        "dialog": "A: 你的家大吗? B: 我的家不大, 但是很舒服。",
    },
    11: {
        "title": "День 11: Хобби",
        "words": "喜欢 xǐhuan - любить, 唱歌 chàng gē - петь, 跳舞 tiàowǔ - танцевать, 看书 kàn shū - читать книгу, 运动 yùndòng - спорт",
        "dialog": "A: 你喜欢做什么? B: 我喜欢唱歌。",
    },
    12: {
        "title": "День 12: В университете",
        "words": "老师 lǎoshī - учитель, 学生 xuésheng - студент, 学习 xuéxí - учиться, 学校 xuéxiào - школа, 课 kè - урок",
        "dialog": "A: 你是学生吗? B: 是, 我是学生。",
    },
    13: {
        "title": "День 13: Путешествия",
        "words": "去 qù - идти, 来 lái - приходить, 飞机 fēijī - самолёт, 火车 huǒchē - поезд, 哪里 nǎlǐ - где",
        "dialog": "A: 你去哪里? B: 我去北京。",
    },
    14: {
        "title": "День 14: Здоровье",
        "words": "身体 shēntǐ - тело, 健康 jiànkāng - здоровый, 生病 shēngbìng - болеть, 医生 yīshēng - врач, 药 yào - лекарство",
        "dialog": "A: 你怎么了? B: 我生病了。",
    },
    15: {
        "title": "День 15: Финальный экзамен HSK 1",
        "words": "Повторение всех 150 слов из 14 дней + пробный HSK",
        "dialog": "A: 你好! B: 你好! 你叫什么? A: 我叫... 我是中国人...",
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
        # Если бот не может проверить подписку, не блокируем пользователя.
        pass

    await q.edit_message_text(WELCOME, reply_markup=main_menu_keyboard())


async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    text = (
        "📚 Как проходит курс?\n\n"
        "• 15 дней, каждый день - 1 урок из книги Developing Chinese\n"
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
        "• Урок 1-5 из Developing Chinese\n"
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
        [InlineKeyboardButton("✉️ Связаться", url=CONTACT_URL)],
        [InlineKeyboardButton("⬅️ Назад", callback_data="back_menu")],
    ]
    await q.edit_message_text(text, reply_markup=InlineKeyboardMarkup(kb))


async def buy(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()

    plans = {
        "buy_15": ("СТАРТ - 15 дней", "35 TJS"),
        "buy_30": ("СТАНДАРТ - 30 дней", "70 TJS"),
        "buy_45": ("МАКСИМУМ - 45 дней", "105 TJS"),
    }
    name, price = plans[q.data]
    user_id = q.from_user.id

    text = (
        f"Отличный выбор! Ты выбрал: {name} 🎉\n"
        f"К оплате: {price}\n\n"
        "Оплати на кошелёк:\n"
        f"💳 {WALLET_NUMBER}\n"
        f"👤 {WALLET_NAME}\n\n"
        "После оплаты пришли скрин чека + свой ID в директ 👇\n"
        f"👉 {CONTACT_USERNAME}\n"
        f"Твой ID: {user_id}\n\n"
        "Напиши в директ: «Оплатил» + скрин + этот ID — и мы сразу откроем доступ!"
    )
    kb = [
        [InlineKeyboardButton("✉️ Отправить чек - Связаться", url=CONTACT_URL)],
        [InlineKeyboardButton("📚 Начать День 1 (демо - бесплатно)", callback_data="day_1")],
        [InlineKeyboardButton("⬅️ К ценам", callback_data="tariffs")],
    ]
    await q.edit_message_text(text, reply_markup=InlineKeyboardMarkup(kb))


# ===== КОМАНДЫ ДЛЯ ДОСТУПА =====
async def id_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"Твой ID: {update.message.from_user.id}\n\n"
        f"Перешли этот ID + скрин чека сюда: {CONTACT_USERNAME}"
    )


async def grant_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.from_user.id != ADMIN_ID:
        await update.message.reply_text("❌ Ты не админ!")
        return

    try:
        user_id = int(context.args[0])
        PAID_USERS.add(user_id)
        save_paid()
        await update.message.reply_text(
            f"✅ Доступ открыт для {user_id}!\n"
            "Теперь он может проходить все 15 дней."
        )
        await context.bot.send_message(
            chat_id=user_id,
            text="🎉 Оплата подтверждена! Тебе открыт весь курс 15 дней! "
                 "Жми /start и начинай День 1!",
        )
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
        f"📖 {lesson['title']}\n\nЗадание 1/10: Новые слова 📝\n\n"
        f"{lesson['words']}\n\nПрочитай 3 раза вслух. Готов?",
        "Задание 2/10: Тоны 🎵\n\nПовтори за мной:\n"
        "Mā - мама, Mǎ - лошадь\nNǐ hǎo - привет\n\n"
        "Какой тон в слове 好? 3-й или 1-й?",
        f"Задание 3/10: Диалог 💬\n\n{lesson['dialog']}\n\n"
        "Прочитай диалог вслух 2 раза.",
        "Задание 4/10: Переведи ✍️\n\n"
        "Переведи: «Привет, как тебя зовут?»\n"
        "Подсказка: используй слова из этого урока.",
        "Задание 5/10: Грамматика 📐\n\n"
        "В китайском нет «быть» как в русском.\n"
        "我是学生 - Я студент.\nСоставь: «Я - ...» про себя.",
        "Задание 6/10: Аудирование 👂\n\n"
        "Представь: ты слышишь «xièxie».\n"
        "Что это значит? Ответь в уме, потом проверь.",
        f"Задание 7/10: Чтение 📖\n\nПрочитай и переведи:\n{lesson['dialog']}",
        "Задание 8/10: Говорение 🗣️\n\n"
        "Запиши голосовое (себе) - расскажи про себя на китайском из слов этого дня.",
        "Задание 9/10: Иероглифы ✏️\n\n"
        "Напиши 5 раз иероглиф из этого урока.\n"
        "Например: 你, 好, 我, 谢, 中",
        f"Задание 10/10: Мини-тест ✅\n\nТы сегодня выучил:\n"
        f"{lesson['words']}\n\nТы молодец! Завтра - новый урок, новые слова!",
    ]
    return tasks[task - 1]


async def day_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()

    day = int(q.data.split("_")[1])
    user_id = q.from_user.id

    # День 1 доступен всем, остальные дни — оплатившим и админу.
    if day > 1 and user_id not in PAID_USERS and user_id != ADMIN_ID:
        text = (
            f"🔒 День {day} закрыт!\n\n"
            "Это платный урок. День 1 ты можешь пройти бесплатно, "
            "а дальше - только после оплаты.\n\n"
            f"Твой ID: {user_id}\n"
            "Оплати и пришли чек + ID сюда 👇"
        )
        kb = [
            [InlineKeyboardButton("💰 Купить курс", callback_data="tariffs")],
            [InlineKeyboardButton("✉️ Связаться", url=CONTACT_URL)],
        ]
        await q.edit_message_text(text, reply_markup=InlineKeyboardMarkup(kb))
        return

    context.user_data["day"] = day
    context.user_data["task"] = 1
    kb = [[InlineKeyboardButton("➡️ Дальше", callback_data="day_next")]]
    await q.edit_message_text(
        day_task_text(day, 1),
        reply_markup=InlineKeyboardMarkup(kb),
    )


async def day_next(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()

    day = context.user_data.get("day", 1)
    task = context.user_data.get("task", 1) + 1
    context.user_data["task"] = task

    if task > 10:
        next_day = day + 1

        if next_day > 15:
            await q.edit_message_text(
                "🏆 Ты прошёл все 15 дней! Ты герой! "
                "Пришли нам «Готово» и получи сертификат!",
                reply_markup=InlineKeyboardMarkup([
                    [InlineKeyboardButton("✉️ Связаться", url=CONTACT_URL)]
                ]),
            )
            return

        kb = [[InlineKeyboardButton(
            f"➡️ Перейти к Дню {next_day}",
            callback_data=f"day_{next_day}",
        )]]
        await q.edit_message_text(
            f"🎉 День {day} пройден!\n\n"
            f"Завтра тебя ждёт: {LESSONS[next_day]['title']}",
            reply_markup=InlineKeyboardMarkup(kb),
        )
        return

    kb = [[InlineKeyboardButton("➡️ Дальше", callback_data="day_next")]]
    await q.edit_message_text(
        day_task_text(day, task),
        reply_markup=InlineKeyboardMarkup(kb),
    )


def main():
    if not TOKEN:
        raise RuntimeError(
            "Не задан BOT_TOKEN. Добавь BOT_TOKEN в Environment Variables Render."
        )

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

    # Важно: day_start обрабатывает только day_1, day_2 и т. д.
    # Кнопка day_next обрабатывается отдельным обработчиком ниже.
    app_telegram.add_handler(
        CallbackQueryHandler(day_start, pattern=r"^day_[0-9]+$")
    )
    app_telegram.add_handler(
        CallbackQueryHandler(day_next, pattern=r"^day_next$")
    )

    print("Bot started...")
    app_telegram.run_polling()


if __name__ == "__main__":
    main()
