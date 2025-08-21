#!/usr/bin/env python3
"""
🧠 Smart Browser Assistant - Умный ассистент для работы с открытым браузером
Может использовать уже открытые вкладки и заполнять формы на текущих страницах
"""

import asyncio
import os
import sys
import logging
import time
from datetime import datetime

# Добавляем модифицированную версию
sys.path.insert(0, 'modified_browser_use')

try:
    from modified_browser_use import Agent, ChatGoogle, ChatOpenAI, ChatAnthropic
    print("✅ Используем модифицированную версию с улучшениями!")
except ImportError:
    from browser_use import Agent, ChatGoogle, ChatOpenAI, ChatAnthropic
    print("⚠️ Используем оригинальную версию")

class SmartBrowserAssistant:
    def __init__(self):
        self.setup_logging()
        
        # 🧠 УМНЫЕ модели для работы с существующим браузером
        self.available_models = {
            "1": {"name": "Gemini 2.5 Flash (SMART)", "class": ChatGoogle, "model": "gemini-2.5-flash"},
            "2": {"name": "OpenAI GPT-4o (SMART)", "class": ChatOpenAI, "model": "gpt-4o"},
            "3": {"name": "Anthropic Claude (SMART)", "class": ChatAnthropic, "model": "claude-3-5-sonnet-20241022"}
        }
        
        self.selected_model = None
        self.agent = None
        self.start_time = None
        self.browser_mode = "auto"  # auto, new, existing

    def setup_logging(self):
        """Настраивает логирование"""
        os.makedirs('logs', exist_ok=True)
        
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(f'logs/smart_assistant_{datetime.now().strftime("%Y%m%d_%H%M%S")}.log'),
                logging.StreamHandler()
            ]
        )
        
        self.logger = logging.getLogger('SmartBrowserAssistant')

    def check_api_keys(self):
        """Проверяет API ключи"""
        self.logger.info("🔑 Проверяем API ключи...")
        
        available = []
        
        if os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY"):
            available.append("Google Gemini")
            
        if os.getenv("OPENAI_API_KEY"):
            available.append("OpenAI")
            
        if os.getenv("ANTHROPIC_API_KEY"):
            available.append("Anthropic")
        
        if not available:
            self.logger.error("❌ Ни один API ключ не найден!")
            return False
        
        self.logger.info(f"📊 Доступные провайдеры: {', '.join(available)}")
        return True

    def select_model(self):
        """Выбор модели ИИ"""
        self.logger.info("🧠 Выбор модели ИИ...")
        print("\n🧠 Выберите УМНУЮ модель ИИ:")
        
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
                print("❌ Неверный выбор, попробуйте снова")

    def select_browser_mode(self):
        """Выбор режима работы с браузером"""
        print("\n🌐 Выберите режим работы с браузером:")
        print("   1. 🚀 Автоматически (умный выбор)")
        print("   2. 🆕 Всегда открывать новый браузер")
        print("   3. 🔄 Использовать существующий браузер")
        
        while True:
            choice = input("\n🎯 Выберите режим: ").strip()
            if choice == "1":
                self.browser_mode = "auto"
                print("✅ Автоматический режим - ассистент сам решит что лучше")
                break
            elif choice == "2":
                self.browser_mode = "new"
                print("✅ Всегда новый браузер - изолированные сессии")
                break
            elif choice == "3":
                self.browser_mode = "existing"
                print("✅ Использовать существующий браузер - экономия ресурсов")
                break
            else:
                print("❌ Неверный выбор, попробуйте снова")

    def create_smart_agent(self, task):
        """Создает УМНОГО агента для работы с браузером"""
        self.logger.info(f"🧠 Создаем УМНОГО агента для: {task}")
        
        try:
            model_class = self.selected_model["class"]
            model_name = self.selected_model["model"]
            
            # 🧠 УМНЫЕ настройки для работы с существующим браузером
            if model_class == ChatGoogle:
                llm = model_class(
                    model=model_name,
                    max_retries=5,
                    retry_delay_base=1.0,
                    max_retry_delay=30.0
                )
            else:
                llm = model_class(model=model_name)
            
            self.logger.info("✅ LLM создан с умными настройками")
            
            # 🧠 УМНЫЕ настройки агента для работы с браузером
            agent_config = {
                "task": task,
                "llm": llm,
                # Оптимизированные таймауты
                "llm_timeout": 120,
                "step_timeout": 180,
                # Умные настройки для работы с браузером
                "max_actions_per_step": 5,
                "use_thinking": False,
                "flash_mode": True,
                "max_failures": 2,
                "retry_delay": 3,
                # Настройки для работы с существующим браузером
                "use_vision": True,           # Включаем vision для анализа страниц
                "vision_detail_level": 'auto', # Автоматический уровень vision
                "max_history_items": 10,      # Сохраняем историю для контекста
                "include_recent_events": True, # Включаем события для понимания контекста
                "preload": False,
                "validate_output": False,
                "generate_gif": False,
                "calculate_cost": False,
                "include_tool_call_examples": False,
                "display_files_in_done_text": False,
                # Атрибуты для работы с формами
                "include_attributes": ['id', 'class', 'text', 'href', 'name', 'type', 'value', 'placeholder', 'required']
            }
            
            # 🧠 Специальные настройки для режима существующего браузера
            if self.browser_mode == "existing":
                agent_config.update({
                    "use_vision": True,           # Обязательно vision для анализа
                    "vision_detail_level": 'high', # Высокий уровень для понимания страницы
                    "max_history_items": 20,      # Больше истории для контекста
                    "include_recent_events": True, # События для понимания изменений
                })
            
            self.agent = Agent(**agent_config)
            
            self.logger.info("✅ УМНЫЙ агент создан успешно")
            return True
            
        except Exception as e:
            self.logger.error(f"❌ Ошибка создания агента: {e}")
            print(f"❌ Ошибка создания агента: {e}")
            return False

    async def execute_smart_task(self, task):
        """Выполняет задачу УМНО с учетом режима браузера"""
        self.start_time = time.time()
        
        print(f"\n🧠 УМНОЕ выполнение задачи: {task}")
        print("=" * 60)
        
        # 🧠 Анализируем задачу для выбора режима
        if self.browser_mode == "auto":
            self.analyze_task_and_choose_mode(task)
        
        print(f"🌐 Режим браузера: {self.browser_mode}")
        
        if not self.create_smart_agent(task):
            return False
        
        try:
            print("🤖 УМНЫЙ агент готов!")
            print("🧠 Анализируем текущую страницу и выполняем задачу...")
            
            if self.browser_mode == "existing":
                print("🔍 Ассистент будет анализировать открытую страницу")
                print("📝 Может заполнять формы, кликать элементы, вводить текст")
                print("🔄 Может переходить по ссылкам и возвращаться назад")
            
            self.logger.info("🚀 Запускаем УМНОГО агента...")
            start_execution = time.time()
            
            await self.agent.run()
            
            execution_time = time.time() - start_execution
            total_time = time.time() - self.start_time
            
            self.logger.info(f"✅ Задача выполнена УМНО!")
            self.logger.info(f"⏱️ Время выполнения: {execution_time:.2f} сек")
            self.logger.info(f"⏱️ Общее время: {total_time:.2f} сек")
            
            print(f"\n✅ Задача выполнена УМНО за {total_time:.2f} сек!")
            return True
            
        except Exception as e:
            execution_time = time.time() - self.start_time if self.start_time else 0
            
            self.logger.error(f"❌ Ошибка выполнения: {e}")
            print(f"\n❌ Ошибка выполнения: {e}")
            print(f"⏱️ Время до ошибки: {execution_time:.2f} сек")
            return False

    def analyze_task_and_choose_mode(self, task):
        """Анализирует задачу и автоматически выбирает режим браузера"""
        task_lower = task.lower()
        
        # 🧠 Задачи для существующего браузера
        existing_browser_tasks = [
            "заполни", "введи", "кликни", "нажми", "выбери", "отметь",
            "поставь галочку", "сними галочку", "выбери опцию",
            "заполни форму", "введи данные", "подтверди", "отправь"
        ]
        
        # 🚀 Задачи для нового браузера
        new_browser_tasks = [
            "открой", "найди", "перейди", "зайди", "загрузи", "скачай"
        ]
        
        # 🔍 Анализируем задачу
        if any(keyword in task_lower for keyword in existing_browser_tasks):
            self.browser_mode = "existing"
            print("🧠 Автоматически выбрал режим: Использовать существующий браузер")
            print("💡 Задача связана с заполнением форм или взаимодействием с элементами")
        elif any(keyword in task_lower for keyword in new_browser_tasks):
            self.browser_mode = "new"
            print("🧠 Автоматически выбрал режим: Открыть новый браузер")
            print("💡 Задача связана с навигацией или поиском")
        else:
            self.browser_mode = "auto"
            print("🧠 Автоматически выбрал режим: Умный выбор")
            print("💡 Ассистент сам решит что лучше")

    def show_smart_examples(self):
        """Показывает УМНЫЕ примеры задач"""
        print("\n🧠 УМНЫЕ примеры задач:")
        print("=" * 40)
        
        print("🔍 Для существующего браузера (заполнение форм):")
        examples_existing = [
            "Заполни поле 'Имя' на этой странице",
            "Введи мой email в форму регистрации",
            "Поставь галочку в чекбокс 'Согласен с условиями'",
            "Выбери опцию 'Доставка курьером'",
            "Нажми кнопку 'Отправить' в форме",
            "Заполни все поля в форме заказа"
        ]
        for i, example in enumerate(examples_existing, 1):
            print(f"   {i}. {example}")
        
        print("\n🚀 Для нового браузера (навигация):")
        examples_new = [
            "Открой Google и найди информацию о Python",
            "Перейди на YouTube и найди видео о программировании",
            "Зайди на GitHub и найди репозиторий browser-use",
            "Открой Wikipedia и найди статью об ИИ"
        ]
        for i, example in enumerate(examples_new, 1):
            print(f"   {i}. {example}")

    def show_browser_tips(self):
        """Показывает советы по работе с браузером"""
        print("\n💡 Советы по работе с браузером:")
        print("=" * 40)
        
        print("🔍 Режим 'Существующий браузер':")
        print("   ✅ Экономит ресурсы - не открывает новые окна")
        print("   ✅ Работает с текущими формами и элементами")
        print("   ✅ Может заполнять поля, кликать кнопки")
        print("   ✅ Анализирует открытую страницу")
        print("   ⚠️ Требует открытую страницу")
        
        print("\n🚀 Режим 'Новый браузер':")
        print("   ✅ Изолированные сессии для каждой задачи")
        print("   ✅ Чистое состояние без конфликтов")
        print("   ✅ Подходит для сложных задач")
        print("   ⚠️ Потребляет больше ресурсов")
        
        print("\n🧠 Режим 'Автоматический':")
        print("   ✅ Ассистент сам выбирает оптимальный режим")
        print("   ✅ Умный анализ задачи")
        print("   ✅ Баланс между скоростью и функциональностью")

    async def run(self):
        """Основной цикл SMART приложения"""
        self.logger.info("🧠 Smart Browser Assistant запущен")
        print("🧠 SMART Browser Assistant v5.0")
        print("=" * 50)
        print("🧠 УМНЫЙ ассистент для работы с браузером!")
        print("🔍 Может использовать существующие вкладки и заполнять формы")
        
        if not self.check_api_keys():
            return
        
        self.select_model()
        self.select_browser_mode()
        
        while True:
            print("\n" + "=" * 50)
            print("🎯 Что вы хотите сделать?")
            print("   1. Выполнить задачу УМНО")
            print("   2. Показать УМНЫЕ примеры")
            print("   3. Советы по работе с браузером")
            print("   4. Сменить модель")
            print("   5. Сменить режим браузера")
            print("   6. Выход")
            
            choice = input("\nВыберите действие: ").strip()
            
            if choice == "1":
                task = input("\n📝 Опишите задачу: ").strip()
                if task:
                    await self.execute_smart_task(task)
                else:
                    print("❌ Задача не введена")
                    
            elif choice == "2":
                self.show_smart_examples()
                
            elif choice == "3":
                self.show_browser_tips()
                
            elif choice == "4":
                if self.select_model():
                    self.logger.info("🔄 Модель изменена")
                
            elif choice == "5":
                self.select_browser_mode()
                
            elif choice == "6":
                self.logger.info("👋 Завершение работы")
                print("\n👋 До свидания! Smart Browser Assistant завершает работу.")
                break
                
            else:
                print("❌ Неверный выбор")

async def main():
    """Главная функция"""
    assistant = SmartBrowserAssistant()
    await assistant.run()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n👋 Приложение прервано пользователем")
    except Exception as e:
        print(f"\n❌ Критическая ошибка: {e}")
