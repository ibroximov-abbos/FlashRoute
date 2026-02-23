import asyncio
import logging
import sys
from os import getenv
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, html
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, BotCommand
from aiogram import F
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
import aiohttp



#TOKEN = getenv("BOT_TOKEN")
TOKEN=getenv('BOT_TOKEN')
DOMAIN=getenv('DOMAIN')


dp = Dispatcher()



@dp.message(CommandStart())
async def command_start_handler(message: Message) -> None:

    await message.answer(f"Hello, {html.bold(message.from_user.full_name)}!")



class UrlStates(StatesGroup):
    waiting_for_url = State()
    waiting_for_count_redirect = State()
    

@dp.message(Command("newUrl"))
async def command_create_new_url_handler(message: Message, state: FSMContext) -> None:
    await message.answer("Iltimos havolani yuboring")
    await state.set_state(UrlStates.waiting_for_url)

@dp.message(UrlStates.waiting_for_url, F.text)
async def handle_url(message: Message, state: FSMContext) -> None:
    url = message.text
    API_URL = 'http://web:8000/'
    async with aiohttp.ClientSession() as session:
        try:
            async with session.post(
                f"{API_URL}/create-short-url/",
                json={"long_url": url}
            ) as response:
                if response.status == 200:
                    data = await response.json()
                    print(data)
                    short_code = data.get("short_code")
                    await message.answer(
                        f"Qisqa kod: {short_code}\nQisqa havola:\n{DOMAIN}/redirect/{short_code}"
                    )
                else:
                    await message.answer(" Xatolik yuz berdi!")
        except Exception as e:
            await message.answer(f" Server bilan bog'lanishda xatolik: {str(e)}")
    
    await state.clear()     


@dp.message(Command("countRedirect"))
async def command_count_link_redirect_handler(message: Message, state: FSMContext) -> None:
    await message.answer("Iltimos qisqa kodni yuboring")
    await state.set_state(UrlStates.waiting_for_count_redirect)

@dp.message(UrlStates.waiting_for_count_redirect, F.text)
async def handle_url(message: Message, state: FSMContext) -> None:
    short_code = message.text
    API_URL = 'http://web:8000/'
    async with aiohttp.ClientSession() as session:
        try:
            async with session.get(
                f"{API_URL}/count-link-redirect/{short_code}/"
            ) as response:
                if response.status == 200:
                    data = await response.json()
                    clickcs_count = data.get("clicks")
                    await message.answer(
                        f"Qisqa kod: {short_code}\nYo'naltirishlar soni: {clickcs_count}"
                    )
                else:
                    await message.answer(" Xatolik yuz berdi!")
        except Exception as e:
            await message.answer(f" Server bilan bog'lanishda xatolik: {str(e)}")
    
    await state.clear()     


async def set_commands(bot: Bot):
    commands = [
        BotCommand(command="start", description="Botni ishga tushirish"),
        BotCommand(command="newUrl", description="Yangi urlni qisqartirish"),
        BotCommand(command="countRedirect", description="Qisqa urlga yo'naltirishlar sonini aniqlash"),
    ]
    await bot.set_my_commands(commands)


async def main() -> None:
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await dp.start_polling(bot)



if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())