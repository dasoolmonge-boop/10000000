# debug_bot.py
print("=" * 50)
print("ПОСТРОЧНАЯ ОТЛАДКА BOT.PY")
print("=" * 50)

print("1. Начало файла")

print("2. Импорт asyncio")
import asyncio

print("   ✅ asyncio импортирован")

print("3. Импорт logging")
import logging

print("   ✅ logging импортирован")

print("4. Импорт re")
import re

print("   ✅ re импортирован")

print("5. Импорт sqlite3")
import sqlite3

print("   ✅ sqlite3 импортирован")

print("6. Импорт datetime")
from datetime import datetime

print("   ✅ datetime импортирован")

print("7. Импорт sys")
import sys

print("   ✅ sys импортирован")

print("8. Импорт aiogram...")
try:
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

    print("   ✅ aiogram импортирован")
except Exception as e:
    print(f"   ❌ Ошибка импорта aiogram: {e}")

print("9. Импорт db_cakes...")
try:
    from db_cakes import (
        init_db, get_available_cakes, get_cake_info,
        add_cake, update_cake, delete_cake,
        get_all_cakes_for_admin, create_order,
        get_active_orders, get_completed_orders, complete_order,
        get_cakes_by_ids, get_cake, cancel_order,
        get_cancelled_orders, mark_cake_as_available
    )

    print("   ✅ db_cakes импортирован")
except Exception as e:
    print(f"   ❌ Ошибка импорта db_cakes: {e}")
    import traceback

    traceback.print_exc()

print("10. Настройка логирования")
try:
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    logger = logging.getLogger(__name__)
    print("   ✅ Логирование настроено")
except Exception as e:
    print(f"   ❌ Ошибка настройки логирования: {e}")

print("11. Определение констант")
try:
    TOKEN = "8714739961:AAG9l-7-G7duRNKuNtarP7rTchfvZQFCMxo"
    ADMIN_ID = 1066867845
    MINI_APP_URL = "https://ваш-проект.bothost.ru"
    DB_NAME = "cake_shop.db"
    print(f"   ✅ TOKEN: {TOKEN[:10]}...")
    print(f"   ✅ ADMIN_ID: {ADMIN_ID}")
    print(f"   ✅ DB_NAME: {DB_NAME}")
except Exception as e:
    print(f"   ❌ Ошибка определения констант: {e}")

print("12. Инициализация bot и dp")
try:
    bot = Bot(token=TOKEN)
    storage = MemoryStorage()
    dp = Dispatcher(storage=storage)
    print("   ✅ bot и dp инициализированы")
except Exception as e:
    print(f"   ❌ Ошибка инициализации: {e}")

print("13. Определение классов состояний")
try:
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


    print("   ✅ Классы состояний определены")
except Exception as e:
    print(f"   ❌ Ошибка определения классов: {e}")

print("14. Определение функций клавиатур")
try:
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


    def is_admin(user_id: int) -> bool:
        return user_id == ADMIN_ID


    def validate_phone(phone: str) -> bool:
        pattern = r'^[\+]?[(]?[0-9]{1,3}[)]?[-\s\.]?[(]?[0-9]{1,4}[)]?[-\s\.]?[0-9]{1,4}[-\s\.]?[0-9]{1,9}$'
        return re.match(pattern, phone) is not None


    print("   ✅ Функции определены")
except Exception as e:
    print(f"   ❌ Ошибка определения функций: {e}")

print("15. Файл полностью загружен!")
print("=" * 50)
print("Теперь должен запуститься main()")
print("=" * 50)

# Попытка запустить main
try:
    from bot import main

    print("✅ main импортирована")
except Exception as e:
    print(f"❌ Не удалось импортировать main: {e}")

input("Нажмите Enter для выхода...")