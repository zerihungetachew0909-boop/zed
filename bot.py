import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
import pdfplumber
import os

import os
TOKEN = os.getenv("TOKEN")

pdf_text = ""

# PDF ማንበብ
def read_pdf(file_path):
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    return text.lower()


# PDF ሲላክ
async def handle_document(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global pdf_text

    document = update.message.document

    if document.mime_type != "application/pdf":
        await update.message.reply_text("❌ Maaloo PDF qofa ergi")
        return

    file = await context.bot.get_file(document.file_id)
    file_path = "file.pdf"
    await file.download_to_drive(file_path)

    pdf_text = read_pdf(file_path)

    await update.message.reply_text("✅ PDF galmeeffame! Amma maqaa barreessi.")


# ስም ሲፈለግ
async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global pdf_text

    if pdf_text == "":
        await update.message.reply_text("📄 Maaloo faayilaa PDF ergaa")
        return

    name = update.message.text.lower()

    if name in pdf_text:
        await update.message.reply_text("✅ Passportin keessan bahee jira")
    else:
        await update.message.reply_text("❌ Passportin keessan hin baane")


# Main
def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(MessageHandler(filters.Document.ALL, handle_document))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))

    print("🤖 Bot started...")
    app.run_polling()


if __name__ == "__main__":
    main()