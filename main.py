import logging
import json
import requests
from telegram import Update, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.constants import ParseMode, ChatAction
from telegram.ext import Application, CommandHandler, ContextTypes, CallbackQueryHandler

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logging.getLogger("httpx").setLevel(logging.WARNING)

logger = logging.getLogger(__name__)

RAABIN = "https://gateway.raabin.net/api/v2/rabincryptos"
ABANTETHER = "https://api.abantether.com/api/v2/manager/coins"
SARFE = "https://sarfe.erfjab.com/api/prices"
BTCTURK = "https://api.btcturk.com/api/v2/ticker?pairSymbol=USDTTRY"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    
    chatId = update.effective_chat.id
    await context.bot.sendChatAction(chat_id=chatId, action=ChatAction.TYPING)
    
    raabin = requests.get(RAABIN)
    if raabin.status_code == 200:
        raabin = raabin.json()
        usdtRaabin = raabin[2]["otc_buy_sell"]["buy"]
        status1 = "🔸"
    else:
        usdtRaabin = 0
        status1 = "❗"
        
    abantether = requests.get(ABANTETHER)
    if abantether.status_code == 200:
        abantether = abantether.json()
        usdtAbantether = abantether["data"][0]["price_buy"]
        status2 = "🔸"
    else:
        usdtAbantether = 0
        status2 = "❗"

    sarfe = requests.get(SARFE)
    if sarfe.status_code == 200:
        sarfe = sarfe.json()
        usdSarfe1 = sarfe.get("usd1",0)
        usdSarfe2 = sarfe.get("usd2",0)
        trySarfe1 = sarfe.get("try1",0)
        trySarfe2 = sarfe.get("try2",0)
        status3 = "🔸"
    else:
        status3 = "❗"
        
    btcturk = requests.get(BTCTURK)
    if btcturk.status_code == 200:
        btcturk = btcturk.json()
        usdtBtcturk = btcturk["data"][0]["last"]
        status4 = "🔸"
    else:
        usdtBtcturk = 0
        status4 = "❗"
        
    msg = f"""
{status1} Raabin: <b>{usdtRaabin}</b> Toman
{status2} AbanTether: <b>{usdtAbantether}</b> Toman
----------------------------------------------------
{status3} Sarfe USD: 
🔺<b>{usdSarfe1}</b> Toman 🔻<b>{usdSarfe2}</b> Toman
{status3} Sarfe TRY:
🔺<b>{trySarfe1}</b> Toman 🔻<b>{trySarfe2}</b> Toman
----------------------------------------------------
{status4} BtcTurk: <b>{usdtBtcturk}</b> TRY
    """
    
    await context.bot.sendMessage(
        chat_id=chatId,
        text=msg,
        parse_mode=ParseMode.HTML,
        reply_markup=InlineKeyboardMarkup(
            [[InlineKeyboardButton("Refresh 🔄️",callback_data="refresh")]]
        )
    )

def main() -> None:
    """Run the bot."""
    token = json.load(open("config.json"))["token"]
    application = Application.builder().token(token).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(start))

    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()