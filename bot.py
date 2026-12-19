import os
import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.storage.memory import MemoryStorage

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID"))
CHANNEL_LINK = os.getenv("CHANNEL_LINK")

ADMIN_USERNAME = "wamsovv7"
CARD_NUMBER = "+992 977 78 66 22"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(storage=MemoryStorage())

class Pay(StatesGroup):
    waiting_check = State()

def main_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📚 Дарс", callback_data="dars")],
        [InlineKeyboardButton(text="💰 Нарх", callback_data="narh")],
        [InlineKeyboardButton(text="✅ Пардохт кардан", callback_data="pay")],
        [InlineKeyboardButton(text="🧾 Равон кардани чек", callback_data="check")],
        [InlineKeyboardButton(text="📞 Алоқа", callback_data="aloka")],
    ])

def back_btn():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="⬅️ Бозгашт", callback_data="menu")]
    ])

@dp.message(CommandStart())
async def start(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(
        "🇨🇳 <b>Хуш омадед ба Chinese Academy!</b>\n\n"
        "📖 Омӯзиши забони чинӣ аз сифр то HSK 3\n"
        "📚 Дарсҳо аз рӯйи китоби Developing Chinese\n"
        "🎓 Забони чиниро бо мо омӯзед!\n\n"
        "Интихоб кун:",
        reply_markup=main_menu(), parse_mode="HTML"
    )

@dp.callback_query(F.data == "menu")
async def menu(call: CallbackQuery, state: FSMContext):
    await state.clear()
    await call.message.edit_text(
        "🇨🇳 <b>Хуш омадед ба Chinese Academy!</b>\n\nИнтихоб кун:",
        reply_markup=main_menu(), parse_mode="HTML"
    )
    await call.answer()

@dp.callback_query(F.data == "dars")
async def dars(call: CallbackQuery):
    await call.message.edit_text(
        "📚 <b>DEVELOPING CHINESE</b>\n\n"
        "⭐ Беҳтарин китоб барои аз 0 омӯхтан!\n\n"
        "Агар ин китобро пурра тамом кунӣ, ту ба сатҳи <b>HSK 3</b> мерасӣ.\n\n"
        "📌 Дарсҳо дар <b>канали пӯшида</b> гузошта мешаванд.\n"
        "📅 Админ санаро интихоб карда, дарсҳоро дар канал мефиристад.\n"
        "🔒 Барои дастрасӣ аввал пардохт кун, баъд туро ба канал илова мекунем.\n\n"
        "🎁 <b>Дарси аввал - БЕПУЛ!</b>\n"
        f"Сабти ном: @{ADMIN_USERNAME}",
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="✅ Пардохт кардан", callback_data="pay")],
            [InlineKeyboardButton(text="⬅️ Бозгашт", callback_data="menu")],
        ]), parse_mode="HTML"
    )
    await call.answer()

@dp.callback_query(F.data == "narh")
async def narh(call: CallbackQuery):
    await call.message.edit_text(
        "💰 <b>НАРХҲО | Chinese Academy</b>\n\n"
        "🔥 <b>КУРСИ 15 РӮЗА - 50 сомонӣ</b>\n"
        "• 15 рӯз пурра омӯзиш\n"
        "• Дарсҳо дар канали пӯшида\n\n"
        "🔥 <b>КУРСИ 30 РӮЗА - 100 сомонӣ</b>\n"
        "• 30 рӯз пурра омӯзиш\n"
        "• Дарсҳо дар канали пӯшида\n\n"
        "Пас аз пардохт туро ба канал илова мекунем ✅",
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="✅ Курси 15 рӯза - 50с", callback_data="pay_15")],
            [InlineKeyboardButton(text="✅ Курси 30 рӯза - 100с", callback_data="pay_30")],
            [InlineKeyboardButton(text="⬅️ Бозгашт", callback_data="menu")],
        ]), parse_mode="HTML"
    )
    await call.answer()

@dp.callback_query(F.data == "pay")
async def pay_menu(call: CallbackQuery):
    await call.message.edit_text(
        "✅ <b>ПАРДОХТ</b>\n\nКурсро интихоб кун:",
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="Курси 15 рӯза - 50с", callback_data="pay_15")],
            [InlineKeyboardButton(text="Курси 30 рӯза - 100с", callback_data="pay_30")],
            [InlineKeyboardButton(text="⬅️ Бозгашт", callback_data="menu")],
        ]), parse_mode="HTML"
    )
    await call.answer()

@dp.callback_query(F.data.in_(["pay_15", "pay_30"]))
async def pay_course(call: CallbackQuery, state: FSMContext):
    course = "15 рӯза - 50 сомонӣ" if call.data == "pay_15" else "30 рӯза - 100 сомонӣ"
    await state.update_data(course=course)
    await call.message.edit_text(
        f"✅ <b>ПАРДОХТ</b>\n\n"
        f"Курси интихобшуда: <b>{course}</b>\n\n"
        f"Пардохт кунед:\n"
        f"💳 Карта DC NEXT:\n<code>{CARD_NUMBER}</code>\n"
        f"(барои нусхабардорӣ зер кун)\n\n"
        f"📌 Дар комментарий username-и худро навис\n\n"
        f"Баъд тугмаи <b>«Равон кардани чек»</b>-ро зер кун 👇",
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="🧾 Равон кардани чек", callback_data="check")],
            [InlineKeyboardButton(text="⬅️ Бозгашт", callback_data="menu")],
        ]), parse_mode="HTML"
    )
    await call.answer()

@dp.callback_query(F.data == "check")
async def check_start(call: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    if "course" not in data:
        await call.answer("Аввал курсро интихоб кун!", show_alert=True)
        await pay_menu(call)
        return
    await state.set_state(Pay.waiting_check)
    await call.message.edit_text(
        "🧾 <b>Чекатро ин ҷо равон кун!</b>\n\n"
        "📸 Акси чекро фирист.\n"
        "Админ тафтиш карда, туро ба канал илова мекунад.",
        reply_markup=back_btn(), parse_mode="HTML"
    )
    await call.answer()

@dp.message(Pay.waiting_check, F.photo)
async def check_photo(message: Message, state: FSMContext):
    data = await state.get_data()
    course = data.get("course", "Номаълум")
    user = message.from_user
    username = f"@{user.username}" if user.username else "username надорад"

    await message.answer(
        "✅ <b>Чек қабул шуд!</b>\n\n"
        "Интизор шав, админ тафтиш мекунад.\n"
        "Пас аз тасдиқ ссылкаи каналро ҳамин ҷо мефиристем.",
        reply_markup=main_menu(), parse_mode="HTML"
    )

    await bot.send_photo(
        ADMIN_ID,
        photo=message.photo[-1].file_id,
        caption=(
            f"🧾 <b>ЧЕКИ НАВ!</b>\n\n"
            f"👤 {user.full_name}\n"
            f"🔗 {username}\n"
            f"🆔 <code>{user.id}</code>\n"
            f"📚 Курс: <b>{course}</b>"
        ),
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [
                InlineKeyboardButton(text="✅ Тасдиқ - ба канал", callback_data=f"ok_{user.id}"),
                InlineKeyboardButton(text="❌ Рад", callback_data=f"no_{user.id}"),
            ]
        ]), parse_mode="HTML"
    )
    await state.clear()

@dp.message(Pay.waiting_check)
async def check_wrong(message: Message):
    await message.answer("❌ Фақат акси чекро фирист!")

@dp.callback_query(F.data.startswith("ok_"))
async def approve(call: CallbackQuery):
    if call.from_user.id != ADMIN_ID:
        return
    user_id = int(call.data.split("_")[1])
    try:
        await bot.send_message(
            user_id,
            "🎉 <b>Пардохтат тасдиқ шуд!</b>\n\n"
            "Хуш омадӣ ба Chinese Academy 🇨🇳\n\n"
            f"👇 Ба канали пӯшида даро:\n{CHANNEL_LINK}\n\n"
            "📅 Дарсҳо дар санаи муайянкардаи админ дар канал гузошта мешаванд.\n"
            "Муваффақият! 💪",
            parse_mode="HTML"
        )
        await call.message.edit_caption(
            caption=call.message.caption + "\n\n✅ ТАСДИҚ ШУД - ссылка фиристода шуд",
            reply_markup=None
        )
    except Exception as e:
        await call.answer(f"Хато: {e}", show_alert=True)
    await call.answer()

@dp.callback_query(F.data.startswith("no_"))
async def reject(call: CallbackQuery):
    if call.from_user.id != ADMIN_ID:
        return
    user_id = int(call.data.split("_")[1])
    try:
        await bot.send_message(
            user_id,
            f"❌ <b>Чек тасдиқ нашуд.</b>\n\nБа админ навис: @{ADMIN_USERNAME}",
            parse_mode="HTML"
        )
        await call.message.edit_caption(
            caption=call.message.caption + "\n\n❌ РАД ШУД",
            reply_markup=None
        )
    except Exception as e:
        await call.answer(f"Хато: {e}", show_alert=True)
    await call.answer()

@dp.callback_query(F.data == "aloka")
async def aloka(call: CallbackQuery):
    await call.message.edit_text(
        "📞 <b>АЛОҚА</b>\n\n"
        f"👤 Админ: @{ADMIN_USERNAME}\n"
        f"📱 Номер: {CARD_NUMBER}",
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="✍️ Ба админ навиштан", url=f"https://t.me/{ADMIN_USERNAME}")],
            [InlineKeyboardButton(text="⬅️ Бозгашт", callback_data="menu")],
        ]), parse_mode="HTML"
    )
    await call.answer()

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
