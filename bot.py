import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")
CHANNEL = "@chinesecademy"

LESSONS = {
    1: "Дарси 1: 你好 - Nǐ hǎo - Салом",
    2: "Дарси 2: 谢谢 - Xièxie - Ташаккур",
    3: "Дарси 3: 再见 - Zàijiàn - Хайр",
    4: "Дарси 4: 中国 - Zhōngguó - Чин",
    5: "Дарси 5: 好吃 - Hǎochī - Бомаза",
    6: "Дарси 6: 水 - Shuǐ - Об",
    7: "Дарси 7: 爱 - Ài - Муҳаббат",
    8: "Дарси 8: 朋友 - Péngyou - Дӯст",
    9: "Дарси 9: 学习 - Xuéxí - Омӯхтан",
    10: "Дарси 10: 今天 - Jīntiān - Имрӯз",
    11: "Дарси 11: 明天 - Míngtiān - Фардо",
    12: "Дарси 12: 大 - Dà - Калон",
    13: "Дарси 13: 小 - Xiǎo - Хурд",
    14: "Дарси 14: 好 - Hǎo - Хуб",
    15: "Дарси 15: 恭喜! Табрик! 🎉"
}

async def check_sub(user_id, context):
    try:
        member = await context.bot.get_chat_member(CHANNEL, user_id)
        return member.status in ["member", "administrator", "creator"]
    except:
        return False
