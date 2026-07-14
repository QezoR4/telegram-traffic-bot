# 🤖 Телеграм-бот со статистикой пользователей

Бот подсчитывает количество уникальных пользователей, которые нажали `/start`, и показывает статистику только администраторам.

## ✨ Возможности

- ✅ Подсчёт уникальных пользователей
- 👥 Команда `/stats` для просмотра общего числа пользователей
- 🔐 Доступ к статистике только у администраторов
- 💾 Хранение данных в SQLite
- 🚀 Готов к развёртыванию на VPS через systemd

## 📋 Требования

- Python 3.8+
- VPS или любой сервер на Ubuntu/Debian
- Токен бота от [@BotFather](https://t.me/botfather)
- Ваш Telegram ID (узнать у [@userinfobot](https://t.me/userinfobot))

## 🚀 Быстрый старт

1. **Клонируйте репозиторий**
   ```bash
   git clone https://github.com/ваш_логин/telegram-avito-bot.git
   cd telegram-avito-bot
   ```

2. **Установите зависимости**
   ```bash
   pip3 install python-telegram-bot
   ```

3. **Настройте переменные окружения**
   Создайте файл `.env`:
   ```bash
   nano .env
   ```
   Вставьте свои данные:
   ```
   BOT_TOKEN=1234567890:ABCdefGHIjklMNOpqrsTUVwxyz
   ADMIN_IDS=987654321,123456789
   ```
   - `BOT_TOKEN` – токен от @BotFather
   - `ADMIN_IDS` – список Telegram ID администраторов через запятую (без пробелов)

4. **Запустите бота**
   ```bash
   python3 bot.py
   ```

## 📦 Развёртывание на VPS через systemd

### 1. Установите необходимые пакеты
```bash
apt update && apt upgrade -y
apt install python3 python3-pip git screen nano -y
```

### 2. Создайте папку проекта
```bash
mkdir telegram-bot
cd telegram-bot
```

### 3. Загрузите код и создайте `.env` (как описано выше)

### 4. Установите библиотеку
```bash
pip3 install python-telegram-bot
```

### 5. Создайте службу systemd
```bash
nano /etc/systemd/system/telegram-bot.service
```
Вставьте:
```
[Unit]
Description=Telegram Bot
After=network.target

[Service]
User=root
WorkingDirectory=/root/telegram-bot
EnvironmentFile=/root/telegram-bot/.env
ExecStart=/usr/bin/python3 /root/telegram-bot/bot.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

### 6. Запустите и включите автозагрузку
```bash
systemctl daemon-reload
systemctl enable telegram-bot
systemctl start telegram-bot
systemctl status telegram-bot
```

## 🎮 Команды бота

| Команда | Описание | Доступ |
|---------|----------|--------|
| `/start` | Регистрирует пользователя и выводит приветствие | Всем |
| `/stats` | Показывает общее количество пользователей | Только администраторам |

## 👥 Добавление нескольких администраторов

Укажите все Telegram ID в `ADMIN_IDS` через запятую:
```
ADMIN_IDS=987654321,123456789,555555555
```

**Как узнать свой Telegram ID:** Напишите любому боту [@userinfobot](https://t.me/userinfobot).

## 🗄️ База данных

Бот автоматически создаёт SQLite-базу `users.db` при первом запуске. Структура таблицы:
```sql
CREATE TABLE users (
    user_id INTEGER PRIMARY KEY,
    username TEXT
);
```

## 🔧 Управление ботом через systemd

| Действие | Команда |
|----------|---------|
| Посмотреть логи | `journalctl -u telegram-bot -f` |
| Перезапустить | `systemctl restart telegram-bot` |
| Остановить | `systemctl stop telegram-bot` |
| Запустить | `systemctl start telegram-bot` |
| Статус | `systemctl status telegram-bot` |

## 📂 Структура проекта

```
telegram-bot/
├── bot.py          # Основной код бота
├── .env            # Переменные окружения (не в репозитории)
├── users.db        # База данных SQLite (создаётся автоматически)
└── .gitignore      # Список игнорируемых файлов
```

## 🔒 Важно о безопасности

- ❌ **Никогда не коммитьте** файлы `.env` и `users.db` в Git
- ✅ Используйте переменные окружения для хранения секретов
- ✅ Держите `ADMIN_IDS` в тайне
- ✅ Для продакшена рекомендуется запускать бота от непривилегированного пользователя (не root)

## 📝 Лицензия

Проект является открытым. Вы можете свободно использовать и модифицировать его.

## 🤝 Внесение вклада

1. Сделайте форк репозитория
2. Создайте ветку для вашей фичи (`git checkout -b feature/your-feature`)
3. Сделайте коммит (`git commit -m 'Add some feature'`)
4. Отправьте изменения (`git push origin feature/your-feature`)
5. Откройте Pull Request

## 📧 Поддержка

Если у вас возникли проблемы, создайте Issue на GitHub или свяжитесь с автором репозитория.

---
