from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

from bot.keyboards.start_keyboard import start_keyboard

router = Router()


@router.message(CommandStart())
async def start_handler(message: Message):
    await message.answer_photo(
        photo="https://i.ibb.co/MyGy4bJj/image.png",
        caption=(
            "Приветствую тебя в боте пополнения UC❤️\n\n"
            "Это автоматический бот, который работает 24/7 ⏰\n\n"
            "Перед началом работы прочтите наше "
            "<a href='https://uc-shop.me/rules.html'>польз. соглашение</a>\n"
            "Также наша <a href='https://uc-shop.me/politica.html'>политика конфиденциальности</a>\n\n"
            "Для продолжения работы жмите кнопку ниже"
        ),
        reply_markup=start_keyboard(),
    )