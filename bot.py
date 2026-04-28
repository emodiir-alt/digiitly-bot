import asyncio
from telegram import Bot

TELEGRAM_TOKEN = "8735823778:AAG7AFOzFYAv3-Nbma9AZeaDFzU1VC5zeIQ"
CHANNEL_ID = "@DIGIITLY"

async def send_news():
    bot = Bot(token=TELEGRAM_TOKEN)
    news = "🤖 أخبار التقنية اليوم\n\nيواصل الذكاء الاصطناعي تطوره بشكل متسارع في 2026، مع إطلاق نماذج جديدة تتفوق على البشر في مهام متعددة.\n\n#DIGIITLY #تقنية #ذكاء_اصطناعي"
    await bot.send_message(chat_id=CHANNEL_ID, text=news)
    print("تم النشر بنجاح!")

asyncio.run(send_news())
