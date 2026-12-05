from aiogram import F, types
from aiogram.filters import StateFilter, Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, CallbackQuery

from data.config import CHANNELS
from loader import dp, bot
from filters.privateFilter import PrivateFilter
from states import NewPostStatesGroup
from keyboards.inline import chooseYes, confirmPost


# 1. Boshlash
@dp.message(PrivateFilter(), StateFilter(None), Command("new_post"))
async def newPostHandler(message: Message, state: FSMContext):
    await message.answer(
        f"Ism-familiyangizni kiriting yoki Telegram fullname'ingizni olaveraylikmi?\n\n"
        f"Telegram fullname'ingiz: {message.from_user.full_name}",
        reply_markup=await chooseYes()
    )

    await state.set_state(NewPostStatesGroup.fullname)


# 2. Telegram fullname'dan foydalanish
@dp.callback_query(StateFilter(NewPostStatesGroup.fullname), F.data == "yes")
async def newPostFullnameYesHandler(query: CallbackQuery, state: FSMContext):

    await state.update_data(
        fullname=query.from_user.full_name
    )

    await query.answer()
    await query.message.answer(
        "Endi bilgan texnologiyalaringizni vergul (,) bilan ajratib yuboring."
    )

    await state.set_state(NewPostStatesGroup.technologies)


# 3. Fullname'ni qo'lda kiritish
@dp.callback_query(StateFilter(NewPostStatesGroup.fullname), F.data == "no")
async def newPostFullnameNoHandler(query: CallbackQuery):

    await query.answer()
    await query.message.answer("Ism-familiyangizni kiriting.")


@dp.message(StateFilter(NewPostStatesGroup.fullname), F.text)
async def newPostFullnameHandler(message: Message, state: FSMContext):

    await state.update_data(fullname=message.text)

    await message.answer(
        "Endi bilgan texnologiyalaringizni vergul (,) bilan ajratib yuboring."
    )

    await state.set_state(NewPostStatesGroup.technologies)


# 4. Technologies
@dp.message(StateFilter(NewPostStatesGroup.technologies), F.text)
async def newPostTechnologyHandler(message: Message, state: FSMContext):

    await state.update_data(technologies=message.text)

    await message.answer("Yoshingizni kiriting.")

    await state.set_state(NewPostStatesGroup.age)


# 5. Age
@dp.message(StateFilter(NewPostStatesGroup.age), F.text)
async def newPostAgeHandler(message: Message, state: FSMContext):

    if not message.text.isdigit():
        await message.answer("Iltimos, yoshingizni raqam bilan kiriting.")
        return

    await state.update_data(age=int(message.text))

    await message.answer("Qaysi yo'nalishda ishlamoqchisiz?")

    await state.set_state(NewPostStatesGroup.direction)


# 6. Direction
@dp.message(StateFilter(NewPostStatesGroup.direction), F.text)
async def newPostDirectionHandler(message: Message, state: FSMContext):

    await state.update_data(direction=message.text)

    await message.answer(
        "Qancha oylik maosh kutyapsiz?\n"
        "Masalan: 300$ yoki kelishiladi."
    )

    await state.set_state(NewPostStatesGroup.salary)


# 7. Salary
@dp.message(StateFilter(NewPostStatesGroup.salary), F.text)
async def newPostSalaryHandler(message: Message, state: FSMContext):

    await state.update_data(salary=message.text)

    await message.answer(
        "O'zingiz haqingizda qo'shimcha ma'lumot bering."
    )

    await state.set_state(NewPostStatesGroup.information)


# 8. Information
@dp.message(StateFilter(NewPostStatesGroup.information), F.text)
async def newPostInformationHandler(message: Message, state: FSMContext):

    await state.update_data(information=message.text)

    await message.answer(
        "Telefon raqamingizni kiriting.\n"
        "Masalan: +998901234567"
    )

    await state.set_state(NewPostStatesGroup.phoneNumber)


# 9. Phone number
@dp.message(StateFilter(NewPostStatesGroup.phoneNumber), F.text)
async def newPostPhoneNumberHandler(message: Message, state: FSMContext):

    await state.update_data(phoneNumber=message.text)

    data = await state.get_data()

    preview = (
        "📋 <b>Yangi e'lon ma'lumotlari:</b>\n\n"
        f"👤 Ism-familiya: {data['fullname']}\n"
        f"💻 Texnologiyalar: {data['technologies']}\n"
        f"🎂 Yosh: {data['age']}\n"
        f"🎯 Yo'nalish: {data['direction']}\n"
        f"💰 Maosh: {data['salary']}\n"
        f"📝 Ma'lumot: {data['information']}\n"
        f"📞 Telefon: {data['phoneNumber']}\n\n"
        "Ma'lumotlarni tasdiqlaysizmi?"
    )

    await message.answer(
        preview,
        reply_markup=await confirmPost()
    )

    await state.set_state(NewPostStatesGroup.confirmed)


# 10. Tasdiqlash
@dp.callback_query(StateFilter(NewPostStatesGroup.confirmed), F.data == "confirm")
async def newPostConfirmHandler(query: CallbackQuery, state: FSMContext):

    data = await state.get_data()

    # Bu yerda ma'lumotlarni kanalga yuborish yoki
    # database'ga saqlash mumkin.

    await query.answer("E'lon tasdiqlandi!")

    await query.message.edit_text(
        "✅ Ma'lumotlaringiz muvaffaqiyatli qabul qilindi!"
    )
    text = "\n".join(query.message.text.split("\n")[:-1])

    await bot.send_message(CHANNELS[0], text=text)

    await state.clear()


# 11. Bekor qilish
@dp.callback_query(StateFilter(NewPostStatesGroup.confirmed), F.data == "cancel")
async def newPostCancelHandler(query: CallbackQuery, state: FSMContext):

    await query.answer("E'lon bekor qilindi.")

    await query.message.edit_text(
        "❌ E'lon yaratish bekor qilindi."
    )

    await state.clear()