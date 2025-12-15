from telegram.ext import Application, CommandHandler, MessageHandler, filters
from telegram import ReplyKeyboardMarkup
from datetime import datetime
import random
import os

TOKEN = os.environ.get('BOT_TOKEN')

def get_keyboard():
    keyboard = [
        ['/start', '/who', '/rand 1 100'],
        ['Дата и время', 'Случайный факт'],
        ['Фото', 'Голосовое']
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

async def start_command(update, context):
    keyboard = get_keyboard()
    await update.message.reply_text("Привет! Я бот!", reply_markup=keyboard)

async def who_command(update, context):
    message = update.message
    await update.message.reply_text(f"ID чата: {message.chat_id}", reply_markup=get_keyboard())

async def rand_command(update, context):
    await update.message.reply_text(f"Число: {random.randint(1, 100)}", reply_markup=get_keyboard())

async def handle_text(update, context):
    text = update.message.text
    if text == "Дата и время":
        await update.message.reply_text(f"{datetime.now().strftime('%d.%m.%Y %H:%M:%S')}", reply_markup=get_keyboard())
    elif text == "Случайный факт":
        await update.message.reply_text("Факт!", reply_markup=get_keyboard())
    elif text == "Фото":
        await update.message.reply_text("Отправь фото!", reply_markup=get_keyboard())
    elif text == "Голосовое":
        await update.message.reply_text("Не понимаю голосовые!", reply_markup=get_keyboard())
    else:
        await update.message.reply_text("Используй кнопки!", reply_markup=get_keyboard())

async def handle_photo(update, context):
    await update.message.reply_text("Фото получено!", reply_markup=get_keyboard())

def main():
    application = Application.builder().token(TOKEN).build()

    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("who", who_command))
    application.add_handler(CommandHandler("rand", rand_command))

    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))
    application.add_handler(MessageHandler(filters.PHOTO, handle_photo))

    application.run_polling()

if __name__ == '__main__':
    main()