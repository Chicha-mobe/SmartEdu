from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Мои учебники")],
        [KeyboardButton(text="Решалка"), KeyboardButton(text="Конспект")],
        [KeyboardButton(text="Написать в поддержку")]
    ],
    resize_keyboard=True
)

from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def subjects_keyboard(subjects: list[str]):
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text=s)] for s in subjects],
        resize_keyboard=True
    )

def authors_keyboard(authors: list[str]):
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text=a)] for a in authors],
        resize_keyboard=True
    )
