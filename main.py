import logging
import json
import requests
from telegram import Update
from telegram.constants import ParseMode
from telegram.ext import Application, CommandHandler, ContextTypes

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logging.getLogger("httpx").setLevel(logging.WARNING)

logger = logging.getLogger(__name__)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    
    raabin = requests.get("https://gateway.raabin.net/api/v2/rabincryptos")
    if raabin.status_code == 200:
        raabin = raabin.json()
        usdtRaabin = raabin[2]["otc_buy_sell"]["buy"]
    else:
        usdtRaabin = 0
    abantether = requests.get("https://api.abantether.com/api/v2/manager/coins")
    if abantether.status_code == 200:
        abantether = abantether.json()
        usdtAbantether = abantether["data"][0]["price_buy"]
    else:
        usdtAbantether = 0
    sarfe = requests.get("https://sarfe.erfjab.com/api/prices")
    if sarfe.status_code == 200:
        sarfe = sarfe.json()
        usdSarfe = sarfe["usd1"]
        trySarfe = sarfe["try1"]
    else:
        usdSarfe = 0

    status1 = "❗" if usdtRaabin == 0 else "🔸"
    status2 = "❗" if usdtAbantether == 0 else "🔸"
    status3 = "❗" if usdSarfe == 0 else "🔸"
    status4 = "❗" if trySarfe == 0 else "🔸"

    msg = f"""
{status1} Raabin: <b>{usdtRaabin}</b> Toman
{status2} AbanTether: <b>{usdtAbantether}</b> Toman
{status3} Sarfe USD: <b>{usdSarfe}</b> Toman
----------------------------------------------------
{status4} Sarfe TRY: <b>{trySarfe}</b> Toman
    """
    await update.message.reply_text(
        msg,
        parse_mode=ParseMode.HTML
        )


def main() -> None:
    """Run the bot."""
    token = json.load(open("config.json"))["token"]
    application = Application.builder().token(token).build()

    application.add_handler(CommandHandler("start", start))

    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()