#!/usr/bin/env python3
# starter.py - Универсальный запускатор для бота и мини-приложения

import os
import sys
import subprocess
import threading
import time
import signal
import logging
from pathlib import Path

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger("STARTER")

# Для Windows - фикс кодировки
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding='utf-8', errors='ignore')
    sys.stderr.reconfigure(encoding='utf-8', errors='ignore')


# Цвета для вывода (отключаем для Windows если проблемы)
class Colors:
    HEADER = '' if sys.platform == "win32" else '\033[95m'
    BLUE = '' if sys.platform == "win32" else '\033[94m'
    GREEN = '' if sys.platform == "win32" else '\033[92m'
    YELLOW = '' if sys.platform == "win32" else '\033[93m'
    RED = '' if sys.platform == "win32" else '\033[91m'
    END = '' if sys.platform == "win32" else '\033[0m'
    BOLD = '' if sys.platform == "win32" else '\033[1m'


def print_color(text, color=Colors.GREEN):
    """Цветной вывод"""
    # Заменяем эмодзи на текст для Windows
    if sys.platform == "win32":
        text = text.replace('🍰', '[CAKE]')
        text = text.replace('🤖', '[BOT]')
        text = text.replace('🌐', '[WEB]')
        text = text.replace('✅', '[OK]')
        text = text.replace('❌', '[ERROR]')
        text = text.replace('🔍', '[INFO]')
        text = text.replace('🛑', '[STOP]')
    print(f"{color}{text}{Colors.END}")
    sys.stdout.flush()


# Процессы для завершения
processes = []


def cleanup(signum=None, frame=None):
    """Очистка процессов при завершении"""
    print_color("\n🛑 Завершение работы...", Colors.YELLOW)
    for proc in processes:
        if proc and proc.poll() is None:
            try:
                proc.terminate()
                proc.wait(timeout=5)
                print_color(f"   ⬛ Процесс {proc.pid} завершен", Colors.BLUE)
            except:
                try:
                    proc.kill()
                    print_color(f"   ⬛ Процесс {proc.pid} принудительно завершен", Colors.RED)
                except:
                    pass
    print_color("✅ Все процессы завершены", Colors.GREEN)
    sys.exit(0)


# Регистрируем обработчик сигналов
signal.signal(signal.SIGINT, cleanup)
signal.signal(signal.SIGTERM, cleanup)


def run_telegram_bot():
    """Запуск Telegram бота"""
    try:
        # Возвращаемся в корневую директорию
        root_dir = Path(__file__).parent
        os.chdir(root_dir)

        bot_path = root_dir / "Крутой тортик" / "bot.py"

        print_color(f"\n🤖 Запуск Telegram бота...", Colors.BLUE)
        print_color(f"   Путь: {bot_path}", Colors.BLUE)

        if not bot_path.exists():
            print_color(f"   ❌ Файл не найден: {bot_path}", Colors.RED)
            return

        # Переходим в папку с ботом
        os.chdir(root_dir / "Крутой тортик")

        # Запускаем бота с правильной кодировкой
        env = os.environ.copy()
        env['PYTHONIOENCODING'] = 'utf-8'

        proc = subprocess.Popen(
            [sys.executable, "bot.py"],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
            encoding='utf-8',
            errors='ignore',
            env=env
        )

        processes.append(proc)
        print_color(f"   ✅ Бот запущен (PID: {proc.pid})", Colors.GREEN)

        # Выводим логи бота в реальном времени
        for line in proc.stdout:
            if line:
                # Фильтруем ошибки кодировки
                try:
                    clean_line = line.encode('utf-8', errors='ignore').decode('utf-8', errors='ignore')
                    print(f"{Colors.YELLOW}[BOT]{Colors.END} {clean_line.strip()}")
                except:
                    print(f"{Colors.YELLOW}[BOT]{Colors.END} {line.strip()}")
                sys.stdout.flush()

    except Exception as e:
        print_color(f"   ❌ Ошибка запуска бота: {e}", Colors.RED)
        import traceback
        traceback.print_exc()


def run_mini_app():
    """Запуск мини-приложения (Node.js)"""
    try:
        # Возвращаемся в корневую директорию
        root_dir = Path(__file__).parent
        os.chdir(root_dir)

        mini_app_path = root_dir / "telegram-cake-miniapp"

        print_color(f"\n🌐 Запуск мини-приложения...", Colors.BLUE)
        print_color(f"   Путь: {mini_app_path}", Colors.BLUE)

        if not mini_app_path.exists():
            print_color(f"   ❌ Папка не найдена: {mini_app_path}", Colors.RED)
            print_color(f"   Ищу альтернативный путь...", Colors.YELLOW)

            # Пробуем найти папку в других местах
            alt_path = root_dir / "Крутой тортик" / "telegram-cake-miniapp"
            if alt_path.exists():
                mini_app_path = alt_path
                print_color(f"   ✅ Найдена альтернативная папка: {mini_app_path}", Colors.GREEN)
            else:
                print_color(f"   ❌ Папка не найдена нигде!", Colors.RED)
                return

        # Переходим в папку мини-приложения
        os.chdir(mini_app_path)

        # Проверяем наличие package.json
        if not Path("package.json").exists():
            print_color(f"   ❌ package.json не найден", Colors.RED)
            return

        # Устанавливаем зависимости если нужно
        if not Path("node_modules").exists():
            print_color(f"   📦 Установка зависимостей...", Colors.BLUE)
            npm_install = subprocess.run(["npm", "install"], capture_output=True, text=True)
            if npm_install.returncode != 0:
                print_color(f"   ❌ Ошибка установки зависимостей", Colors.RED)
                if npm_install.stderr:
                    print(npm_install.stderr)
                return
            print_color(f"   ✅ Зависимости установлены", Colors.GREEN)

        # Запускаем сервер
        proc = subprocess.Popen(
            ["npm", "start"],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
            encoding='utf-8',
            errors='ignore',
            env=os.environ.copy()
        )

        processes.append(proc)
        print_color(f"   ✅ Мини-приложение запущено (PID: {proc.pid})", Colors.GREEN)

        # Выводим логи сервера
        for line in proc.stdout:
            if line:
                try:
                    clean_line = line.encode('utf-8', errors='ignore').decode('utf-8', errors='ignore')
                    print(f"{Colors.BLUE}[MINI]{Colors.END} {clean_line.strip()}")
                except:
                    print(f"{Colors.BLUE}[MINI]{Colors.END} {line.strip()}")
                sys.stdout.flush()

    except Exception as e:
        print_color(f"   ❌ Ошибка запуска мини-приложения: {e}", Colors.RED)


def check_environment():
    """Проверка окружения"""
    print_color(f"\n🔍 ПРОВЕРКА ОКРУЖЕНИЯ", Colors.HEADER + Colors.BOLD)
    print_color(f"   Текущая директория: {Path.cwd()}", Colors.BLUE)
    print_color(f"   Python: {sys.version}", Colors.BLUE)
    print_color(f"   Исполняемый файл: {sys.executable}", Colors.BLUE)
    print_color(f"   Платформа: {sys.platform}", Colors.BLUE)

    root_dir = Path(__file__).parent

    # Проверяем наличие папок
    required_dirs = ["Крутой тортик", "telegram-cake-miniapp"]
    for dir_name in required_dirs:
        if (root_dir / dir_name).exists():
            print_color(f"   ✅ Папка '{dir_name}' найдена", Colors.GREEN)
        else:
            print_color(f"   ❌ Папка '{dir_name}' не найдена", Colors.RED)

    # Проверяем наличие основных файлов
    bot_file = root_dir / "Крутой тортик" / "bot.py"
    if bot_file.exists():
        print_color(f"   ✅ Файл бота найден", Colors.GREEN)
    else:
        print_color(f"   ❌ Файл бота не найден: {bot_file}", Colors.RED)

    app_file = root_dir / "telegram-cake-miniapp" / "app.js"
    if app_file.exists():
        print_color(f"   ✅ Файл мини-приложения найден", Colors.GREEN)
    else:
        # Проверяем альтернативный путь
        alt_app = root_dir / "Крутой тортик" / "telegram-cake-miniapp" / "app.js"
        if alt_app.exists():
            print_color(f"   ✅ Файл мини-приложения найден (в альтернативном пути)", Colors.GREEN)
        else:
            print_color(f"   ❌ Файл мини-приложения не найден", Colors.RED)


def main():
    """Главная функция"""
    print_color("=" * 60, Colors.HEADER)
    print_color("🍰 ЗАПУСК БОТА И МИНИ-ПРИЛОЖЕНИЯ", Colors.HEADER + Colors.BOLD)
    print_color("=" * 60, Colors.HEADER)

    # Проверяем окружение
    check_environment()

    # Запускаем бота в отдельном потоке
    bot_thread = threading.Thread(target=run_telegram_bot, daemon=True)
    bot_thread.start()

    # Небольшая пауза перед запуском мини-приложения
    time.sleep(2)

    # Запускаем мини-приложение (оно заблокирует основной поток)
    run_mini_app()

    # Ждем завершения потоков
    bot_thread.join()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        cleanup()
    except Exception as e:
        print_color(f"\n❌ Критическая ошибка: {e}", Colors.RED)
        import traceback

        traceback.print_exc()
        cleanup()