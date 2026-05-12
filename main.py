import requests
import os
import time
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters

TOKEN = os.environ['TOKEN']

async def start(update: Update, context):
    await update.message.reply_text('Живой бот. Без цензуры. Отправляй описание.')

async def draw(update: Update, context):
    prompt = update.message.text
    msg = await update.message.reply_text(f'🎨 Генерирую: {prompt[:50]}...')

    # Используем high quality модель с Pollinations (без фильтра)
    url = f'https://image.pollinations.ai/prompt/{prompt}?model=flux&width=768&height=768&nologo=true'

    try:
        response = requests.get(url, timeout=90)

        if response.status_code == 200 and len(response.content) > 1000:
            with open('img.jpg', 'wb') as f:
                f.write(response.content)
            await update.message.reply_photo(photo=open('img.jpg', 'rb'), caption='Вот что вышло по твоему запросу.')
        else:
            await update.message.reply_text(f'Ошибка: {response.status_code}. Попробуй описание короче или проще.')

    except Exception as e:
        await update.message.reply_text(f'Сбой: {str(e)[:100]}. Перешли запрос ещё раз.')

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler('start', start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, draw))
    print('Бот запущен на Pollinations')
    app.run_polling()

if __name__ == '__main__':
    main()
