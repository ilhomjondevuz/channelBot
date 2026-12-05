from aiogram.fsm.state import StatesGroup, State


class NewPostStatesGroup(StatesGroup):
    fullname = State()
    technologies = State()
    age = State()
    direction = State()
    salary = State()
    information = State()
    phoneNumber = State()
    confirmed = State()