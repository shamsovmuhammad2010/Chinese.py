import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
TOKEN = os.environ.get("BOT_TOKEN")
CHANNEL = "@chinesecademy"
LESSONS = {
    1: "Darsi 1: Ni hao - Salom",
    2: "Darsi 2: Xie xie - Tashakkur",
    3: "Darsi 3: Zai jian - Khair",
    4: "Darsi 4: Zhongguo - Chin",
    5: "Darsi 5: Hao chi - Bomaza",
    6: "Darsi 6: Shui - Ob",
    7: "Darsi 7: Ai - Muhabbat",
    8: "Darsi 8: Pengyou - Dust",
    9: "Darsi 9: Xuexi - Omukhtan",
    10: "Darsi 10: Jin tian - Imruz",
    11: "Darsi 11: Ming tian - Fardo",
    12: "Darsi 12: Da - Kalon",
    13: "Darsi 13: Xiao - Khurd",
    14: "Darsi 14: Hao - Khub",
    15: "Darsi 15: Gongxi! Tabrik!"
}
async def check_sub(user_id, context):
    try:
        m = await context.bot.get_chat_member(CHANNEL, user_id)
        return m.status in ["member", "administrator", "creator"]
    except:
        return False
def menu():
    return InlineKeyboardMarkup([[InlineKeyboardButton(f"Darsi {i}", callback_data=f"lesson_{i}")] for i in range(1, 16)])
def sub_kb():
    return InlineKeyboardMarkup([ [InlineKeyboardButton("Obuna shudan", url="https://t.me/chinesecademy")], [InlineKeyboardButton("Proverit", callback_data="check_sub")] ])
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    if await check_sub(uid, context):
        await update.message.reply_text("Khush omadi! Darsro intikhob kun:", reply_markup=menu())
    else:
        await update.message.reply_text("Avval ba kanal obuna shav!", reply_markup=sub_kb())
async def btn(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    uid = q.from_user.id
    if q.data == "check_sub":
        if await check_sub(uid, context):
            await q.edit_message_text("Ofarin! Obuna shudi! Darsro intikhob kun:", reply_markup=menu())
        else:
            await q.answer("Tu hanuz obuna nashudi!", show_alert=True)
        return
    if q.data.startswith("lesson_"):
        if not await check_sub(uid, context):
            await q.edit_message_text("Tu az kanal baromadi! Boz obuna shav!", reply_markup=sub_kb())
            return
        day = int(q.data.split("_")[1])
        kb = InlineKeyboardMarkup([[InlineKeyboardButton("Ba menu", callback_data="back")]])
        try:
            with open(f"darsi{day}.jpg", "rb") as ph:
                await q.message.reply_photo(photo=ph, caption=LESSONS[day], reply_markup=kb)
        except:
            await q.message.reply_text(LESSONS[day], reply_markup=kb)
        return
    if q.data == "back":
        await q.edit_message_text("Darsro intikhob kun:", reply_markup=menu())
def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(btn))
    app.run_polling()
if __name__ == "__main__":
    main()
