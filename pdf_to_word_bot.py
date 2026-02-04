import os
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, CommandHandler, ContextTypes, filters
from pdf2docx import Converter

TOKEN = "8379902459:AAEr2mmcrtlEfXuErh1kVVOqVnraCeX1-qo"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 أهلاً!\n"
        "ابعثلي ملف PDF وأنا بحوّله إلى Word 📄➡️📝"
    )

async def handle_pdf(update: Update, context: ContextTypes.DEFAULT_TYPE):
    file = await update.message.document.get_file()

    pdf_path = f"{update.message.document.file_id}.pdf"
    docx_path = f"{update.message.document.file_id}.docx"

    await file.download_to_drive(pdf_path)
    await update.message.reply_text("⏳ جاري تحويل الملف...")

    try:
        cv = Converter(pdf_path)
        cv.convert(docx_path)
        cv.close()

        await update.message.reply_document(document=open(docx_path, "rb"))

    except Exception as e:
        await update.message.reply_text("❌ صار خطأ أثناء التحويل")

    finally:
        if os.path.exists(pdf_path):
            os.remove(pdf_path)
        if os.path.exists(docx_path):
            os.remove(docx_path)

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.Document.PDF, handle_pdf))

print("🤖 Bot is running...")
app.run_polling()
