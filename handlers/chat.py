from aiogram import Router, F, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext

from states import RegisterState
from keyboards.default import main_menu
from utils import save_user, is_registered

router = Router()


@router.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer("Welcome to the Bot", reply_markup=main_menu)


@router.message(F.text == "My data")
async def start_register(message: types.Message, state: FSMContext):
    user_id = message.from_user.id

    if is_registered(user_id):
        await message.answer("Already registered")
    else:
        await message.answer("Enter your name: ")
        await state.set_state(RegisterState.name)


@router.message(RegisterState.name)
async def get_name(message: types.Message, state: FSMContext):
    await state.update_data(name=message.text)

    await message.answer("Enter your Phone Number: ")
    await state.set_state(RegisterState.phone)


@router.message(RegisterState.phone)
async def get_phone(message: types.Message, state: FSMContext):
    await state.update_data(phone=message.text)

    await message.answer("Enter your Age: ")
    await state.set_state(RegisterState.age)


@router.message(RegisterState.age)
async def get_age(message: types.Message, state: FSMContext):

    data = await state.get_data()
    user_info = {
        "name": data['name'],
        "phone": data['phone'],
        "age": message.text
    }

    save_user(message.from_user.id, user_info)
    await message.answer("Register Done")
    await state.clear()