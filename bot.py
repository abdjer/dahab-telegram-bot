import asyncio
from telegram import Bot

BOT_TOKEN = "8772715905:AAGIr0i1iYWNkpTZgWIi72KgmWc_ZLgltIc"
CHAT_ID = "@dahabexchange"

bot = Bot(token=BOT_TOKEN)

async def main():
    while True:
        await bot.send_message(chat_id=CHAT_ID, text="hi")
        await asyncio.sleep(60)  # كل دقيقة

# Run the async loop
asyncio.run(main())