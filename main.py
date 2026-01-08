from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart, Command

import logging
import asyncio


logging.basicConfig(level=logging.INFO)



TOKEN = ""


bot = Bot(token=TOKEN)


dp = Dispatcher()


@dp.message(CommandStart())
async def start_hendler(message: types.Message):
    await message.answer("Salom hammaga")

@dp.message(Command("help"))
async def help_hendler(message: types.Message):
    await message.answer("Salom nima yordam kerak")

@dp.message(Command("phone"))
async def phone_hendler(message: types.Message):
    await message.answer("Bog'lanish uchun telefon raqam ")

async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())