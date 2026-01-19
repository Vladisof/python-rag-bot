import os
import asyncio
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from dotenv import load_dotenv

load_dotenv()

from app.rag.chatbot import RAGChatbot

# Ініціалізація чатбота
chatbot = RAGChatbot()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привіт! Я RAG чат-бот для питань про Python.\n\n"
        "Просто напиши своє питання, наприклад:\n"
        "- What is a decorator?\n"
        "- How to handle exceptions?\n"
        "- What is the difference between list and tuple?\n\n"
        "Команди:\n"
        "/start - початок\n"
        "/help - допомога\n"
        "/ingest - перезавантажити базу знань"
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Я відповідаю на питання про Python на основі моєї бази знань.\n\n"
        "Теми які я знаю:\n"
        "- Типи даних, змінні\n"
        "- Списки, словники, множини\n"
        "- Функції, класи, ООП\n"
        "- Декоратори, генератори\n"
        "- Async/await\n"
        "- FastAPI, Pydantic\n"
        "- pytest, logging\n\n"
        "Якщо я не знаю відповіді - скажу про це."
    )

async def ingest(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Завантажую базу знань...")
    try:
        docs, chunks = chatbot.ingest_knowledge_base(force_reload=True)
        await update.message.reply_text(f"Готово! Завантажено {docs} документів ({chunks} чанків)")
    except Exception as e:
        await update.message.reply_text(f"Помилка: {str(e)}")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    question = update.message.text
    
    if not chatbot.is_knowledge_base_loaded():
        await update.message.reply_text("База знань порожня. Використай /ingest для завантаження.")
        return
    
    await update.message.reply_text("Думаю...")
    
    try:
        response = chatbot.chat(question, top_k=4)
        
        # Формуємо відповідь
        answer = response.answer
        
        # Додаємо джерела
        if response.sources:
            sources = list(set([s.document for s in response.sources]))
            answer += f"\n\n📚 Джерела: {', '.join(sources)}"
        
        await update.message.reply_text(answer)
        
    except Exception as e:
        await update.message.reply_text(f"Помилка: {str(e)}")

def main():
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    
    if not token:
        print("TELEGRAM_BOT_TOKEN not found in .env")
        print("Get token from @BotFather in Telegram")
        return
    
    app = Application.builder().token(token).build()
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("ingest", ingest))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    print("Telegram bot started...")
    app.run_polling()

if __name__ == "__main__":
    main()
