from aiogram.types import (
    ReplyKeyboardMarkup, KeyboardButton,
    InlineKeyboardMarkup, InlineKeyboardButton
)
from aiogram.utils.keyboard import InlineKeyboardBuilder


# Задание 1: Reply-меню "Привет" / "Пока"
menu_kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Привет"), KeyboardButton(text="Пока")]
    ],
    resize_keyboard=True
)


# Задание 2: Инлайн-кнопки со ссылками (новости/музыка/видео)
links_kb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Новости", url="https://news.ycombinator.com/")],
    [InlineKeyboardButton(text="Музыка", url="https://soundcloud.com/")],
    [InlineKeyboardButton(text="Видео", url="https://www.youtube.com/")]
])


# Задание 3: /dynamic — сначала "Показать больше"
dynamic_start_kb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Показать больше", callback_data="show_more")]
])


# Задание 3: билдер — две кнопки "Опция 1" и "Опция 2"
async def dynamic_options_kb():
    builder = InlineKeyboardBuilder()
    builder.add(InlineKeyboardButton(text="Опция 1", callback_data="opt_1"))
    builder.add(InlineKeyboardButton(text="Опция 2", callback_data="opt_2"))
    return builder.adjust(2).as_markup()
