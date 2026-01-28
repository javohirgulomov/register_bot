from aiogram.fsm.state import StatesGroup, State

class RegisterState(StatesGroup):
    name = State()
    phone = State()
    age = State()