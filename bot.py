import asyncio
import os
from dotenv import load_dotenv

load_dotenv()
bot = Bot(token=os.getenv("BOT_TOKEN"))

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import (
    Message, CallbackQuery,
    ReplyKeyboardMarkup, KeyboardButton,
    InlineKeyboardMarkup, InlineKeyboardButton,
)

dp = Dispatcher()


menu_items = {
    "Espresso": 15,
    "Cappuccino": 20,
    "Latte": 22,
    "Cheesecake": 25,
}


orders = {}


menu = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Menu")],
    [KeyboardButton(text="About")],
    [KeyboardButton(text="My orders")],
], resize_keyboard=True)


buttons = []
for name, price in menu_items.items():
    buttons.append([InlineKeyboardButton(text=f"{name} - {price} TJS",
                                         callback_data=name)])
items_keyboard = InlineKeyboardMarkup(inline_keyboard=buttons)


@dp.message(CommandStart())
async def start(message: Message):
    name = message.from_user.first_name
    await message.answer(f"Hello, {name}! Welcome to our cafe!",
                         reply_markup=menu)


@dp.message()
async def text(message: Message):
    if message.text == "Menu":
        await message.answer("Choose what you want:",
                             reply_markup=items_keyboard)
    elif message.text == "About":
        await message.answer("We make fresh coffee every day")
    elif message.text == "My orders":
        user_orders = orders.get(message.from_user.id, [])
        if not user_orders:
            await message.answer("You have no orders yet")
        else:
            total = 0
            lines = []
            for item in user_orders:
                lines.append(f"- {item} ({menu_items[item]} TJS)")
                total += menu_items[item]
            lines.append(f"Total: {total} TJS")
            await message.answer("\n".join(lines))
    else:
        await message.answer("I do not understand")


@dp.callback_query()
async def order(callback: CallbackQuery):
    await callback.answer()
    item = callback.data
    user_id = callback.from_user.id
    if user_id not in orders:
        orders[user_id] = []
    orders[user_id].append(item)
    await callback.message.answer(f"Order: {item} ({menu_items[item]} TJS)")


async def main():
    await dp.start_polling(bot)


asyncio.run(main())