import sqlite3
import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# ===== Конфигурация =====
TOKEN = os.getenv("BOT_TOKEN")
ADMIN_IDS = list(map(int, os.getenv("ADMIN_IDS", "").split(','))) if os.getenv("ADMIN_IDS") else []

# ===== База данных =====
def init_db():
    conn = sqlite3.connect('users.db')
    cur = conn.cursor()
    cur.execute('''
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            username TEXT
        )
    ''')
    conn.commit()
    conn.close()

def add_user(user_id, username):
    conn = sqlite3.connect('users.db')
    cur = conn.cursor()
    try:
        cur.execute("INSERT INTO users (user_id, username) VALUES (?, ?)", (user_id, username))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()

def get_user_count():
    conn = sqlite3.connect('users.db')
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM users")
    count = cur.fetchone()[0]
    conn.close()
    return count

# ===== Команды =====
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    user_id = user.id
    username = user.username or user.first_name

    is_new = add_user(user_id, username)
    if is_new:
        await update.message.reply_text(f"Привет, {username}! Ты новый пользователь.")
    else:
        await update.message.reply_text(f"С возвращением, {username}!")

async def stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id not in ADMIN_IDS:
        await update.message.reply_text("⛔ У вас нет прав для просмотра статистики.")
        return
    count = get_user_count()
    await update.message.reply_text(f"👥 Всего пользователей, нажавших /start: {count}")

# ===== Запуск =====
def main():
    if not TOKEN or not ADMIN_IDS:
        print("Ошибка: не заданы BOT_TOKEN или ADMIN_IDS")
        return
    init_db()
    application = Application.builder().token(TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("stats", stats))
    print("Бот запущен...")
    application.run_polling()

if __name__ == "__main__":
    main()
