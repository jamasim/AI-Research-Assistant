
import os
import logging
import html

from dotenv import load_dotenv
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

from research_agent import conduct_research

load_dotenv()

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

# Prevent sensitive Telegram API URLs from appearing in logs
logging.getLogger("httpx").setLevel(logging.WARNING)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    await update.message.reply_text(
        "Welcome to AI Research Assistant!\n\n"
        "Send me any research topic.\n"
        "I will generate a structured research report for you."
    )


def clean_report(text):

    # Decode HTML entities
    text = html.unescape(text)

    # Remove unnecessary Markdown formatting
    text = text.replace(r"\*\*", "")
    text = text.replace("**", "")
    text = text.replace(r"\*", "")
    
    # Convert Markdown bullets into readable bullets
    text = text.replace("*   ", "• ")
    text = text.replace("* ", "• ")

    # Remove excessive blank lines
    lines = text.splitlines()
    cleaned_lines = [line.rstrip() for line in lines]

    return "\n".join(cleaned_lines).strip()


def split_report(text, limit=3900):

    paragraphs = text.split("\n")
    messages = []
    current_message = ""

    for paragraph in paragraphs:

        if len(current_message) + len(paragraph) + 1 <= limit:
            current_message += paragraph + "\n"

        else:
            if current_message.strip():
                messages.append(current_message.strip())

            current_message = paragraph + "\n"

    if current_message.strip():
        messages.append(current_message.strip())

    return messages


async def research(update: Update, context: ContextTypes.DEFAULT_TYPE):

    topic = update.message.text.strip()

    if not topic:
        await update.message.reply_text(
            "Please enter a research topic."
        )
        return

    status = await update.message.reply_text(
        "Researching your topic. Please wait..."
    )

    try:

        result = conduct_research(topic)

        if result.startswith("Research error:"):
            await status.edit_text(result)
            return

        result = clean_report(result)

        report_messages = split_report(result)

        await status.edit_text("Research completed! Your report is ready.")

        for message in report_messages:
            await update.message.reply_text(message)

    except Exception as error:

        logging.exception("Research processing failed")

        await status.edit_text(
            "Sorry, an error occurred while generating your report. "
            "Please try again."
        )


def main():

    if not TOKEN:
        raise ValueError("Telegram token missing in .env")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))

    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, research)
    )

    print("AI Research Assistant Bot is running...")

    app.run_polling()


if __name__ == "__main__":
    main()
