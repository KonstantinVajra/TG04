import asyncio

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery

import config
import keyboards as kb

bot = Bot(token=config.BOT_TOKEN)
dp = Dispatcher()


# Задание 1: /start показывает Reply-меню
@dp.message(CommandStart())
async def start(message: Message):
    await message.answer("Выбери действие:", reply_markup=kb.menu_kb)


# Задание 1: обработка Reply-кнопок (они отправляют текст)
@dp.message(F.text == "Привет")
async def hello(message: Message):
    await message.answer(f"Привет, {message.from_user.first_name}!")


@dp.message(F.text == "Пока")
async def bye(message: Message):
    await message.answer(f"До свидания, {message.from_user.first_name}!")


# Задание 2: /links показывает инлайн-ссылки
@dp.message(Command("links"))
async def links(message: Message):
    await message.answer("Полезные ссылки:", reply_markup=kb.links_kb)


# Задание 3: /dynamic показывает кнопку "Показать больше"
@dp.message(Command("dynamic"))
async def dynamic(message: Message):
    await message.answer("Динамическое меню:", reply_markup=kb.dynamic_start_kb)


# Задание 3: по нажатию "Показать больше" заменяем клавиатуру на 2 опции
@dp.callback_query(F.data == "show_more")
async def show_more(callback: CallbackQuery):
    await callback.answer("Показываю варианты", show_alert=True)
    await callback.message.edit_text(
        "Выбери опцию:",
        reply_markup=await kb.dynamic_options_kb()
    )


# Задание 3: нажатие на опции
@dp.callback_query(F.data.in_({"opt_1", "opt_2"}))
async def choose_option(callback: CallbackQuery):
    if callback.data == "opt_1":
        text = "Опция 1"
    else:
        text = "Опция 2"

    await callback.answer()  # просто закрыть "часики"
    await callback.message.answer(text)


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
