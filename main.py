import os
import re
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = os.getenv("TOKEN")

def get_aroodh_pattern(text):
    text = re.sub(r'[^\u0621-\u064A\s]', '', text)
    words = text.split()
    syllables = []
    for word in words:
        i = 0
        while i < len(word):
            if word[i] in "اوياأإآ" and i+1 < len(word):
                syllables.append("ل")
                i += 2
            else:
                syllables.append("س")
                i += 1
    return "".join(syllables)

def detect_bahr(pattern):
    patterns = {
        "الطويل": "سلسل سسلسل",
        "البسيط": "سلس سسلس",
        "الكامل": "لسل لسلسل"
    }
    for bahr, pat in patterns.items():
        if pat.replace(" ", "")[:len(pattern)] == pattern[:len(pat.replace(" ", ""))]:
            return bahr, pat
    return "بحر غير واضح", pattern

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🎭 بوت العروض\nابعثلي بيت شعر نحللو")

async def analyze(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()
    if len(text) < 8:
        await update.message.reply_text("ابعث بيت كامل")
        return
    pattern = get_aroodh_pattern(text)
    bahr, taqtiee = detect_bahr(pattern)
    msg = f"**البحر:** {bahr}\n**التقطيع:** {taqtiee}"
    await update.message.reply_text(msg, parse_mode="Markdown")

def main():
    if not TOKEN:
        print("حط TOKEN في Railway")
        return
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, analyze))
    print("البوت خدام 24/24 ✅")
    app.run_polling()

if __name__ == "__main__":
    main()
