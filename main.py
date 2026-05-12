import requests
import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters

TOKEN = os.environ['TOKEN']
HF_TOKEN = os.environ['HF_TOKEN']

API_URL = "https://api-inference.huggingface.co/models/Linaqruf/anything-v3.0"

headers = {"Authorization": f"Bearer {HF_TOKEN}"}

async def start(update: Update, context):
    await update.message.reply_text('Отправь описание. Я нарисую всё, что ты захочешь. Без цензуры.')

async def draw(update: Update, context):
    prompt = update.message.text
    await update.message.reply_text(f'🎨 Рисую: {prompt[:50]}...')

    payload = {
        "inputs": prompt,
        "parameters": {
            "num_inference_steps": 28,
            "guidance_scale": 7.5
        }
    }

    response = requests.post(API_URL, headers=headers, json=payload, timeout=90)

    if response.status_code == 200:
        with open('img.png', 'wb') as f:
            f.write(response.content)
        await update.message.reply_photo(photo=open('img.png', 'rb'))
    else:
        await update.message.reply_text(f'Ошибка {response.status_code}. Попробуй иначе.')

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler('start', start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, draw))
    app.run_polling()

if __name__ == '__main__':
    main()
