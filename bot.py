
import os
import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
)

logging.basicConfig(level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "سلام! به دستیار هوشمند فایل‌یاب چیتگر خوش آمدید.\n\n"
        "برای جست‌وجوی فایل املاک از دستور /search استفاده کنید.\n"
        "برای راهنما /help را بزنید."
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "راهنمای ربات فایل‌یاب چیتگر:\n\n"
        "/search - جست‌وجوی فایل املاک\n"
        "/sale - فایل‌های فروش\n"
        "/presale - فایل‌های پیش‌فروش\n"
        "/ready - واحدهای آماده\n"
        "/chitgar - فایل‌های شهرک چیتگر\n"
        "/area22 - فایل‌های کل منطقه ۲۲\n"
    )

async def search(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = " ".join(context.args)
    if not query:
        await update.message.reply_text(
            "لطفاً موضوع جست‌وجو را بنویسید.\n"
            "مثال: /search آپارتمان ۱۳۰ متری پهنه D"
        )
        return
    await update.message.reply_text(
        f"درخواست شما ثبت شد:\n{query}\n\n"
        "اتصال به منابع آگهی در حال آماده‌سازی است."
    )

async def sale(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("بخش فایل‌های فروش در حال آماده‌سازی است.")

async def presale(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("بخش فایل‌های پیش‌فروش در حال آماده‌سازی است.")

async def ready(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("بخش واحدهای آماده در حال آماده‌سازی است.")

async def chitgar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("بخش فایل‌های شهرک چیتگر در حال آماده‌سازی است.")

async def area22(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("بخش فایل‌های منطقه ۲۲ در حال آماده‌سازی است.")

def main():
    token = os.environ.get("TELEGRAM_BOT_TOKEN")
    if not token:
        raise RuntimeError("TELEGRAM_BOT_TOKEN is not set")

    app = Application.builder().token(token).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("search", search))
    app.add_handler(CommandHandler("sale", sale))
    app.add_handler(CommandHandler("presale", presale))
    app.add_handler(CommandHandler("ready", ready))
    app.add_handler(CommandHandler("chitgar", chitgar))
    app.add_handler(CommandHandler("area22", area22))

    app.run_polling()

if __name__ == "__main__":
    main()
