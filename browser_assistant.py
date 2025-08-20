#!/usr/bin/env python3
"""
🤖 Browser Assistant - Полноценное приложение для автоматизации браузера
Просто напишите что нужно сделать, и ИИ выполнит это!
"""

import asyncio
import os
import sys
import logging
import time
from datetime import datetime
from browser_use import Agent, ChatGoogle, ChatOpenAI, ChatAnthropic

class BrowserAssistant:
    def __init__(self):
        # Настройка логирования
        self.setup_logging()
        
        self.available_models = {
            "1": {"name": "Gemini 2.5 Flash", "class": ChatGoogle, "model": "gemini-2.5-flash"},
            "2": {"name": "Gemini 1.5 Pro", "class": ChatGoogle, "model": "gemini-1.5-pro"},
            "3": {"name": "OpenAI GPT-4o", "class": ChatOpenAI, "model": "gpt-4o"},
            "4": {"name": "OpenAI GPT-4o-mini", "class": ChatOpenAI, "model": "gpt-4o-mini"},
            "5": {"name": "Anthropic Claude", "class": ChatAnthropic, "model": "claude-3-5-sonnet-20241022"}
        }
        
        self.selected_model = None
        self.agent = None
        self.start_time = None

    def setup_logging(self):
        """Настраивает детальное логирование"""
        # Создаем папку для логов
        os.makedirs('logs', exist_ok=True)
        
        # Настройка логирования
        logging.basicConfig(
            level=logging.DEBUG,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                # Файл логов
                logging.FileHandler(f'logs/browser_assistant_{datetime.now().strftime("%Y%m%d_%H%M%S")}.log'),
                # Консоль
                logging.StreamHandler()
            ]
        )
        
        self.logger = logging.getLogger('BrowserAssistant')
        self.logger.info("🚀 Логирование запущено")

    def check_api_keys(self):
        """Проверяет доступные API ключи"""
        self.logger.info("🔑 Проверяем API ключи...")
        print("🔑 Проверяем доступные API ключи...")
        
        available = []
        
        if os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY"):
            available.append("Google Gemini")
            self.logger.info("✅ GEMINI_API_KEY найден")
        else:
            self.logger.warning("❌ GEMINI_API_KEY не найден")
            
        if os.getenv("OPENAI_API_KEY"):
            available.append("OpenAI")
            self.logger.info("✅ OPENAI_API_KEY найден")
        else:
            self.logger.warning("❌ OPENAI_API_KEY не найден")
            
        if os.getenv("ANTHROPIC_API_KEY"):
            available.append("Anthropic")
            self.logger.info("✅ ANTHROPIC_API_KEY найден")
        else:
            self.logger.warning("❌ ANTHROPIC_API_KEY не найден")
        
        if not available:
            self.logger.error("❌ Ни один API ключ не найден!")
            print("❌ Ни один API ключ не найден!")
            print("💡 Установите переменные окружения:")
            print("   export GEMINI_API_KEY='your_key'")
            print("   export OPENAI_API_KEY='your_key'")
            print("   export ANTHROPIC_API_KEY='your_key'")
            return False
        
        self.logger.info(f"📊 Статус API: {available}")
        print(f"✅ Доступные провайдеры: {', '.join(available)}")
        return True

    def select_model(self):
        """Выбор модели ИИ"""
        self.logger.info("🧠 Выбор модели ИИ...")
        print("\n🧠 Выберите модель ИИ:")
        
        for key, model_info in self.available_models.items():
            print(f"   {key}. {model_info['name']}")
        
        while True:
            choice = input("\n🎯 Выберите номер модели: ").strip()
            if choice in self.available_models:
                self.selected_model = self.available_models[choice]
                self.logger.info(f"✅ Выбрана модель: {self.selected_model['name']}")
                print(f"✅ Выбрана модель: {self.selected_model['name']}")
                break
            else:
                self.logger.warning(f"❌ Неверный выбор: {choice}")
                print("❌ Неверный выбор, попробуйте снова")

    def create_agent(self, task):
        """Создает агента для выполнения задачи"""
        self.logger.info(f"🤖 Создаем агента для задачи: {task}")
        
        try:
            model_class = self.selected_model["class"]
            model_name = self.selected_model["model"]
            
            self.logger.info(f"🔧 Создаем LLM: {model_class.__name__} с моделью {model_name}")
            
            if model_class == ChatGoogle:
                llm = model_class(model=model_name)
            else:
                llm = model_class(model=model_name)
            
            self.logger.info("✅ LLM создан успешно")
            
            self.agent = Agent(task=task, llm=llm)
            self.logger.info("✅ Агент создан успешно")
            return True
            
        except Exception as e:
            self.logger.error(f"❌ Ошибка создания агента: {e}")
            self.logger.error(f"🔍 Тип ошибки: {type(e).__name__}")
            self.logger.error(f"📝 Детали ошибки: {str(e)}")
            print(f"❌ Ошибка создания агента: {e}")
            return False

    async def execute_task(self, task):
        """Выполняет задачу с детальным логированием"""
        self.start_time = time.time()
        
        self.logger.info(f"🚀 Начинаем выполнение задачи: {task}")
        self.logger.info(f"⏰ Время начала: {datetime.now()}")
        self.logger.info(f"🧠 Модель: {self.selected_model['name']}")
        
        print(f"\n🚀 Выполняем задачу: {task}")
        print("=" * 60)
        
        if not self.create_agent(task):
            return False
        
        try:
            print("🤖 Агент создан, начинаем выполнение...")
            print("⏳ Это может занять несколько минут...")
            
            self.logger.info("🚀 Запускаем агента...")
            start_execution = time.time()
            
            await self.agent.run()
            
            execution_time = time.time() - start_execution
            total_time = time.time() - self.start_time
            
            self.logger.info(f"✅ Задача выполнена успешно!")
            self.logger.info(f"⏱️ Время выполнения агента: {execution_time:.2f} сек")
            self.logger.info(f"⏱️ Общее время: {total_time:.2f} сек")
            
            print("\n✅ Задача выполнена успешно!")
            return True
            
        except Exception as e:
            execution_time = time.time() - self.start_time if self.start_time else 0
            
            self.logger.error(f"❌ Ошибка выполнения: {e}")
            self.logger.error(f"⏱️ Время до ошибки: {execution_time:.2f} сек")
            self.logger.error(f"🔍 Тип ошибки: {type(e).__name__}")
            self.logger.error(f"📝 Детали ошибки: {str(e)}")
            
            # Дополнительная диагностика
            self.log_diagnostic_info()
            
            print(f"\n❌ Ошибка выполнения: {e}")
            return False

    def log_diagnostic_info(self):
        """Логирует диагностическую информацию"""
        self.logger.info("🔍 Диагностическая информация:")
        
        # Системная информация
        self.logger.info(f"💻 OS: {os.name}")
        self.logger.info(f"🐍 Python: {sys.version}")
        
        # Переменные окружения
        self.logger.info("🌍 Переменные окружения:")
        for key, value in os.environ.items():
            if 'API' in key or 'KEY' in key:
                masked_value = value[:8] + '...' if len(value) > 8 else '***'
                self.logger.info(f"   {key}: {masked_value}")
        
        # Сетевые тесты
        self.log_diagnostic_network_tests()

    def log_diagnostic_network_tests(self):
        """Тестирует сетевое соединение"""
        self.logger.info("🌐 Тестирование сети...")
        
        try:
            import urllib.request
            import socket
            
            # Тест DNS
            try:
                socket.gethostbyname("www.google.com")
                self.logger.info("✅ DNS работает")
            except Exception as e:
                self.logger.error(f"❌ DNS не работает: {e}")
            
            # Тест HTTP
            try:
                response = urllib.request.urlopen("https://www.google.com", timeout=10)
                self.logger.info(f"✅ HTTP работает, статус: {response.status}")
            except Exception as e:
                self.logger.error(f"❌ HTTP не работает: {e}")
                
        except ImportError:
            self.logger.warning("⚠️ Не удалось импортировать модули для тестирования сети")

    def show_examples(self):
        """Показывает примеры задач"""
        examples = [
            "Открой YouTube и найди хип-хоп музыку, включи её",
            "Найди количество звезд у репозитория browser-use на GitHub",
            "Открой Google и найди погоду в Москве",
            "Найди последние новости об искусственном интеллекте",
            "Открой Wikipedia и найди информацию о Python",
            "Найди рецепт борща на кулинарном сайте",
            "Открой LinkedIn и найди вакансии по Python разработке",
            "Найди цены на iPhone на сайте Apple",
            "Открой Spotify и найди плейлист с рок-музыкой",
            "Найди расписание кинотеатра на сегодня"
        ]
        
        print("\n💡 Примеры задач:")
        for i, example in enumerate(examples, 1):
            print(f"   {i}. {example}")

    def show_logs(self):
        """Показывает последние логи"""
        print("\n📋 Последние логи:")
        print("=" * 40)
        
        log_dir = "logs"
        if os.path.exists(log_dir):
            log_files = [f for f in os.listdir(log_dir) if f.endswith('.log')]
            if log_files:
                latest_log = max(log_files, key=lambda x: os.path.getctime(os.path.join(log_dir, x)))
                log_path = os.path.join(log_dir, latest_log)
                
                try:
                    with open(log_path, 'r', encoding='utf-8') as f:
                        lines = f.readlines()
                        # Показываем последние 20 строк
                        for line in lines[-20:]:
                            print(line.strip())
                except Exception as e:
                    print(f"❌ Ошибка чтения лога: {e}")
            else:
                print("📋 Логи не найдены")
        else:
            print("📁 Папка логов не найдена")

    async def run(self):
        """Основной цикл приложения"""
        self.logger.info("🤖 Browser Assistant запущен")
        print("🤖 Browser Assistant v2.0 with Logging")
        print("=" * 50)
        print("Просто напишите что нужно сделать, и ИИ выполнит это!")
        print("📁 Логи сохраняются в папку 'logs/'")
        
        if not self.check_api_keys():
            return
        
        self.select_model()
        
        while True:
            print("\n" + "=" * 50)
            print("🎯 Что вы хотите сделать?")
            print("   1. Выполнить задачу (с логированием)")
            print("   2. Показать примеры")
            print("   3. Сменить модель")
            print("   4. Показать логи")
            print("   5. Выход")
            
            choice = input("\nВыберите действие: ").strip()
            
            if choice == "1":
                task = input("\n📝 Опишите задачу: ").strip()
                if task:
                    await self.execute_task(task)
                else:
                    self.logger.warning("❌ Задача не введена")
                    print("❌ Задача не введена")
                    
            elif choice == "2":
                self.show_examples()
                
            elif choice == "3":
                if self.select_model():
                    self.logger.info("🔄 Модель изменена")
                
            elif choice == "4":
                self.show_logs()
                
            elif choice == "5":
                self.logger.info("👋 Завершение работы")
                print("\n👋 До свидания! Browser Assistant завершает работу.")
                break
                
            else:
                self.logger.warning(f"❌ Неверный выбор: {choice}")
                print("❌ Неверный выбор")

async def main():
    """Главная функция"""
    assistant = BrowserAssistant()
    await assistant.run()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n👋 Приложение прервано пользователем")
    except Exception as e:
        print(f"\n❌ Критическая ошибка: {e}")
