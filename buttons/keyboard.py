from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


class Keyboard:

    @staticmethod
    def start():
        markup = ReplyKeyboardMarkup(resize_keyboard=True, row_width=3)
        b1 = KeyboardButton("👥 Мои чаты")
        b2 = KeyboardButton("💼 Профиль")
        b3 = KeyboardButton("📑 Информация")
        b4 = KeyboardButton("📀 Библиотека")
        markup.add(b1, b2, b3, b4)

        return markup

