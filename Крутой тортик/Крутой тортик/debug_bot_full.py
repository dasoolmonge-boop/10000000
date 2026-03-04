# debug_bot_full.py
print("=" * 50)
print("ПОСТРОЧНАЯ ОТЛАДКА ВСЕГО ФАЙЛА")
print("=" * 50)

line_num = 0


def log_line(msg):
    global line_num
    line_num += 1
    print(f"[LINE {line_num}] {msg}")


try:
    log_line("Начало файла")

    log_line("Импорт asyncio")
    import asyncio

    log_line("Импорт logging")
    import logging

    log_line("Импорт re")
    import re

    log_line("Импорт sqlite3")
    import sqlite3

    log_line("Импорт sys")
    import sys

    log_line("Импорт datetime")
    from datetime import datetime

    log_line("Импорт aiogram")
    from aiogram import Bot, Dispatcher, types, F
    from aiogram.filters import Command
    from aiogram.fsm.context import FSMContext
    from aiogram.fsm.state import State, StatesGroup
    from aiogram.fsm.storage.memory import MemoryStorage
    from aiogram.types import (
        InlineKeyboardButton, InlineKeyboardMarkup,
        ReplyKeyboardMarkup, KeyboardButton,
        ReplyKeyboardRemove, CallbackQuery,
        WebAppInfo
    )

    log_line("Импорт db_cakes")
    from db_cakes import (
        init_db, get_available_cakes, get_cake_info,
        add_cake, update_cake, delete_cake,
        get_all_cakes_for_admin, create_order,
        get_active_orders, get_completed_orders, complete_order,
        get_cakes_by_ids, get_cake, cancel_order,
        get_cancelled_orders, mark_cake_as_available
    )

    log_line("Настройка логирования")
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    logger = logging.getLogger(__name__)

    log_line("Определение констант")
    TOKEN = "8714739961:AAG9l-7-G7duRNKuNtarP7rTchfvZQFCMxo"
    ADMIN_ID = 1066867845
    MINI_APP_URL = "https://ваш-проект.bothost.ru"

    if not TOKEN:
        logger.error("Токен не найден!")
        sys.exit(1)

    logger.info(f"Инициализация бота с токеном: {TOKEN[:10]}...")
    logger.info(f"Admin ID: {ADMIN_ID}")

    log_line("Инициализация bot и dp")
    bot = Bot(token=TOKEN)
    storage = MemoryStorage()
    dp = Dispatcher(storage=storage)

    DB_NAME = "cake_shop.db"

    log_line("Определение классов состояний")


    class AddCake(StatesGroup):
        waiting_for_photo = State()
        waiting_for_name_price = State()
        waiting_for_description = State()
        waiting_for_weight = State()


    class EditCake(StatesGroup):
        choosing_cake = State()
        choosing_field = State()
        waiting_for_new_name = State()
        waiting_for_new_price = State()
        waiting_for_new_description = State()
        waiting_for_new_weight = State()
        waiting_for_new_photo = State()


    class DeleteCake(StatesGroup):
        confirming = State()


    class OrderStates(StatesGroup):
        in_cart = State()
        waiting_for_name = State()
        waiting_for_phone = State()
        waiting_for_address = State()
        waiting_for_delivery_date = State()
        waiting_for_delivery_time = State()
        waiting_for_wish = State()


    log_line("Определение функций клавиатур")


    def get_user_main_keyboard():
        return ReplyKeyboardMarkup(
            keyboard=[
                [KeyboardButton(text="🎂 Наши торты"), KeyboardButton(text="🛒 Корзина")],
                [KeyboardButton(text="🍰 Открыть каталог"), KeyboardButton(text="📞 Контакты")],
                [KeyboardButton(text="ℹ️ О нас"), KeyboardButton(text="⭐ Акции")]
            ],
            resize_keyboard=True
        )


    def get_admin_main_keyboard():
        return ReplyKeyboardMarkup(
            keyboard=[
                [KeyboardButton(text="🎂 Наши торты"), KeyboardButton(text="🛒 Корзина")],
                [KeyboardButton(text="🍰 Открыть каталог"), KeyboardButton(text="📞 Контакты")],
                [KeyboardButton(text="ℹ️ О нас"), KeyboardButton(text="⚙️ Админ-панель")]
            ],
            resize_keyboard=True
        )


    def get_admin_panel_keyboard():
        return ReplyKeyboardMarkup(
            keyboard=[
                [KeyboardButton(text="➕ Добавить торт"), KeyboardButton(text="✏️ Редактировать торт")],
                [KeyboardButton(text="🗑 Удалить торт"), KeyboardButton(text="📋 Активные заказы")],
                [KeyboardButton(text="✅ Выполненные заказы"), KeyboardButton(text="❌ Отмененные заказы")],
                [KeyboardButton(text="📊 Статистика"), KeyboardButton(text="🔙 Назад в меню")]
            ],
            resize_keyboard=True
        )


    def is_admin(user_id: int) -> bool:
        return user_id == ADMIN_ID


    def validate_phone(phone: str) -> bool:
        pattern = r'^[\+]?[(]?[0-9]{1,3}[)]?[-\s\.]?[(]?[0-9]{1,4}[)]?[-\s\.]?[0-9]{1,4}[-\s\.]?[0-9]{1,9}$'
        return re.match(pattern, phone) is not None


    log_line("Определение хендлеров (начало)")
    # Здесь идут все хендлеры...
    log_line("Все хендлеры определены")

    log_line("Определение функции main")


    async def main():
        try:
            print("🟢 Вход в main()")
            logger.info("Инициализация базы данных...")
            await init_db()
            logger.info("База данных инициализирована")

            logger.info("Удаление вебхука...")
            await bot.delete_webhook(drop_pending_updates=True)
            logger.info("Вебхук удален")

            logger.info("Запуск polling...")
            await dp.start_polling(bot)
        except Exception as e:
            logger.error(f"Ошибка: {e}", exc_info=True)


    log_line("Файл полностью загружен")
    print("=" * 50)
    print("✅ ВСЕ ХОРОШО! Файл загружен без ошибок")
    print("=" * 50)

    log_line("Попытка запуска main()")
    asyncio.run(main())

except Exception as e:
    print(f"\n❌ ОШИБКА на строке {line_num}: {e}")
    import traceback

    traceback.print_exc()
    input("\nНажмите Enter для выхода...")