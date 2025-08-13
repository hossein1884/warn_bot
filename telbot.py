import logging
from requests import Request, Session
from requests.exceptions import ConnectionError, Timeout, TooManyRedirects
import json
from telegram import ForceReply, Update , ChatPermissions
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters
from datetime import datetime, timedelta
logging.basicConfig(format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",level=logging.INFO)
logging.getLogger("httpx").setLevel(logging.WARNING)

logger=logging.getLogger(__name__)
with open("badwords.txt", "r", encoding="utf-8") as f:
    badwords=f.read().strip().split("\n")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a message when the command /start is issued."""
    user = update.effective_user
    

    
    await update.message.reply_html(
        rf"Hi {user.mention_html()}!",
        reply_markup=ForceReply(selective=True),
    )














async def check_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.message
    if not message or not message.text:  # اگر پیام متنی نبود، کاری نکن
        return

    text = message.text
    user = message.from_user
    chat = message.chat

    if "خر" in text:
        try:
            # میوت کردن کاربر به مدت 5 ثانیه
            until_date = datetime.now() + timedelta(seconds=5)
            await context.bot.restrict_chat_member(
                chat_id=chat.id,
                user_id=user.id,
                permissions=ChatPermissions(can_send_messages=False),
                until_date=until_date,
            )
            await message.reply_text(
                f"کاربر {user.first_name} به دلیل استفاده از کلمه نامناسب به مدت 5 ثانیه میوت شد!",
                reply_to_message_id=message.message_id,
            )
        except Exception as e:
            logger.error(f"خطا در میوت کردن کاربر: {e}")
            await message.reply_text("مشکلی در میوت کردن کاربر پیش آمد!")

async def end(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a message when the command /start is issued."""
    user=update.effective_user
    print(user)
    await update.message.reply_html(rf"Goodbye {user.username}!",reply_markup=ForceReply(selective=True),)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a message when the command /help is issued."""
    await update.message.reply_text("Help!")

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Echo the user message."""
    if update.message.text == "hi" : 
        await update.message.reply_text( "Hello Buddy")  
    elif update.message.text in badwords:
        await update.message.reply_text('bad words', reply_to_message_id=update.message.message_id)  
    # else: 
    #     await update.message.reply_text( "wrong question")

async def price_btc(update: Update, context: ContextTypes.DEFAULT_TYPE)->None:
    url = 'https://pro-api.coinmarketcap.com/v1/cryptocurrency/listings/latest'
    
    parameters = {
    'start':'1',
    'limit':'5000',
    'convert':'USD'
    }
    
    headers = {
    'Accepts': 'application/json',
    'Accept-Encoding': 'deflate, gzip',
    'X-CMC_PRO_API_KEY': 'put your coinmarketcap api in here',
    }

    session = Session()
    session.headers.update(headers)
    try:
        response = session.get(url, params=parameters)
        with open("price.json","wb") as f:
            f.write(response._content)
        f=open("price.json","rb")
        f1=json.loads(f.read())
        for i in f1["data"]:
            if i["symbol"]=="BTC":
                await update.message.reply_text( "the Bitcoin dollar price is {}$".format(i["quote"]["USD"]["price"]))
        
            
    except (ConnectionError, Timeout, TooManyRedirects) as e:
        print(e)
    

def main()->None:
    """Start the bot."""
    application=Application.builder().token("8022032775:AAF61Tn-ilBuv2t5wg2yA5MlFDzbu4FEd5A").build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("end", end))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))
    # application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, check_message))
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()