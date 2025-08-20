#!/usr/bin/env python3
"""
⚡ ULTRA FAST Browser Assistant - Экстремальная скорость
Максимальное ускорение для мгновенного выполнения задач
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

class UltraFastBrowserAssistant:
    def __init__(self):
        self.setup_logging()
        
        # ⚡ УЛЬТРА-БЫСТРЫЕ модели
        self.available_models = {
            "1": {"name": "Gemini 2.5 Flash (ULTRA FAST)", "class": ChatGoogle, "model": "gemini-2.5-flash", "ultra_fast": True},
            "2": {"name": "OpenAI GPT-4o-mini (ULTRA FAST)", "class": ChatOpenAI, "model": "gpt-4o-mini", "ultra_fast": True},
            "3": {"name": "Anthropic Claude (ULTRA FAST)", "class": ChatAnthropic, "model": "claude-3-5-sonnet-20241022", "ultra_fast": True}
        }
        
        self.selected_model = None
        self.agent = None
        self.start_time = None

    def setup_logging(self):
        """Минимальное логирование для скорости"""
        os.makedirs('logs', exist_ok=True)
        
        logging.basicConfig(
            level=logging.WARNING,  # Только ошибки для скорости
            format='%(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(f'logs/ultra_fast_{datetime.now().strftime("%Y%m%d_%H%M%S")}.log'),
                logging.StreamHandler()
            ]
        )
        
        self.logger = logging.getLogger('UltraFastBrowserAssistant')

    def check_api_keys(self):
        """Быстрая проверка API ключей"""
        print("🔑 Быстрая проверка API ключей...")
        
        available = []
        
        if os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY"):
            available.append("Google Gemini")
            
        if os.getenv("OPENAI_API_KEY"):
            available.append("OpenAI")
            
        if os.getenv("ANTHROPIC_API_KEY"):
            available.append("Anthropic")
        
        if not available:
            print("❌ Ни один API ключ не найден!")
            return False
        
        print(f"✅ Доступные провайдеры: {', '.join(available)}")
        return True

    def select_model(self):
        """Быстрый выбор модели"""
        print("\n⚡ Выберите УЛЬТРА-БЫСТРУЮ модель:")
        
        for key, model_info in self.available_models.items():
            print(f"   {key}. {model_info['name']}")
        
        while True:
            choice = input("\n🎯 Выберите номер модели: ").strip()
            if choice in self.available_models:
                self.selected_model = self.available_models[choice]
                print(f"✅ Выбрана модель: {self.selected_model['name']}")
                break
            else:
                print("❌ Неверный выбор, попробуйте снова")

    def create_ultra_fast_agent(self, task):
        """Создает УЛЬТРА-БЫСТРОГО агента"""
        print(f"🚀 Создаем УЛЬТРА-БЫСТРОГО агента для: {task}")
        
        try:
            model_class = self.selected_model["class"]
            model_name = self.selected_model["model"]
            
            # ⚡ ЭКСТРЕМАЛЬНЫЕ настройки для максимальной скорости
            if model_class == ChatGoogle:
                llm = model_class(
                    model=model_name,
                    # Минимальные retry для максимальной скорости
                    max_retries=2,        # Было 5, теперь 2
                    retry_delay_base=0.5, # Было 1.0, теперь 0.5
                    max_retry_delay=10.0  # Было 30.0, теперь 10.0
                )
            else:
                llm = model_class(model=model_name)
            
            # ⚡ УЛЬТРА-БЫСТРЫЕ настройки агента
            self.agent = Agent(
                task=task,
                llm=llm,
                # Экстремально быстрые таймауты
                llm_timeout=60,       # Было 120, теперь 60 сек (1 минута)
                step_timeout=90,      # Было 180, теперь 90 сек (1.5 минуты)
                # Максимальные оптимизации
                max_actions_per_step=3,   # Было 5, теперь 3
                use_thinking=False,       # Отключен thinking
                flash_mode=True,          # Flash режим
                max_failures=1,           # Было 2, теперь 1
                retry_delay=2,            # Было 5, теперь 2
                # Дополнительные ускорения
                use_vision=False,         # Отключаем vision для скорости
                vision_detail_level='low', # Минимальный уровень vision
                max_history_items=None,   # Было 5, теперь None (без ограничений)
                include_recent_events=False, # Отключаем события
                preload=False,            # Отключаем предзагрузку
                validate_output=False,    # Отключаем валидацию
                generate_gif=False,       # Отключаем GIF
                calculate_cost=False,     # Отключаем подсчет стоимости
                include_tool_call_examples=False, # Отключаем примеры
                display_files_in_done_text=False, # Отключаем отображение файлов
                include_attributes=['id', 'class', 'text'] # Минимальные атрибуты
            )
            
            print("✅ УЛЬТРА-БЫСТРЫЙ агент создан!")
            return True
            
        except Exception as e:
            print(f"❌ Ошибка создания агента: {e}")
            return False

    async def execute_task_ultra_fast(self, task):
        """Выполняет задачу УЛЬТРА-БЫСТРО"""
        self.start_time = time.time()
        
        print(f"\n⚡ УЛЬТРА-БЫСТРОЕ выполнение: {task}")
        print("=" * 60)
        
        if not self.create_ultra_fast_agent(task):
            return False
        
        try:
            print("🤖 УЛЬТРА-БЫСТРЫЙ агент готов!")
            print("🚀 Начинаем МГНОВЕННОЕ выполнение...")
            print("⏳ Ожидаемое время: 30 секунд - 2 минуты...")
            
            start_execution = time.time()
            
            await self.agent.run()
            
            execution_time = time.time() - start_execution
            total_time = time.time() - self.start_time
            
            print(f"\n⚡ Задача выполнена УЛЬТРА-БЫСТРО за {total_time:.2f} сек!")
            
            if total_time < 60:
                print("🚀 МГНОВЕННО! Менее 1 минуты!")
            elif total_time < 120:
                print("⚡ БЫСТРО! Менее 2 минут!")
            else:
                print("✅ Хорошо! Задача выполнена")
                
            return True
            
        except Exception as e:
            execution_time = time.time() - self.start_time if self.start_time else 0
            
            print(f"\n❌ Ошибка выполнения: {e}")
            print(f"⏱️ Время до ошибки: {execution_time:.2f} сек")
            return False

    def show_ultra_fast_examples(self):
        """Показывает УЛЬТРА-БЫСТРЫЕ примеры"""
        examples = [
            "Открой Google",
            "Найди главную страницу YouTube",
            "Открой Wikipedia",
            "Найди погоду в Москве",
            "Открой GitHub"
        ]
        
        print("\n⚡ УЛЬТРА-БЫСТРЫЕ примеры (30 сек - 2 минуты):")
        for i, example in enumerate(examples, 1):
            print(f"   {i}. {example}")

    def show_speed_tips(self):
        """Показывает советы по ускорению"""
        print("\n💡 Советы для максимальной скорости:")
        print("=" * 40)
        print("1. 🎯 Используйте ПРОСТЫЕ задачи")
        print("2. 🚫 Избегайте сложных действий")
        print("3. ⚡ Выбирайте gemini-2.5-flash")
        print("4. 🔍 Ограничивайте поиск")
        print("5. 📱 Используйте мобильные версии сайтов")

    async def run(self):
        """Основной цикл ULTRA FAST приложения"""
        print("⚡ ULTRA FAST Browser Assistant v4.0")
        print("=" * 50)
        print("🚀 ЭКСТРЕМАЛЬНАЯ СКОРОСТЬ!")
        print("⚡ Выполнение за 30 секунд - 2 минуты!")
        
        if not self.check_api_keys():
            return
        
        self.select_model()
        
        while True:
            print("\n" + "=" * 50)
            print("🎯 Что вы хотите сделать?")
            print("   1. Выполнить задачу УЛЬТРА-БЫСТРО")
            print("   2. Показать УЛЬТРА-БЫСТРЫЕ примеры")
            print("   3. Советы по ускорению")
            print("   4. Сменить модель")
            print("   5. Выход")
            
            choice = input("\nВыберите действие: ").strip()
            
            if choice == "1":
                task = input("\n📝 Опишите ПРОСТУЮ задачу: ").strip()
                if task:
                    await self.execute_task_ultra_fast(task)
                else:
                    print("❌ Задача не введена")
                    
            elif choice == "2":
                self.show_ultra_fast_examples()
                
            elif choice == "3":
                self.show_speed_tips()
                
            elif choice == "4":
                if self.select_model():
                    print("🔄 Модель изменена")
                
            elif choice == "5":
                print("\n👋 До свидания! ULTRA FAST Assistant завершает работу.")
                break
                
            else:
                print("❌ Неверный выбор")

async def main():
    """Главная функция"""
    assistant = UltraFastBrowserAssistant()
    await assistant.run()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n👋 Приложение прервано пользователем")
    except Exception as e:
        print(f"\n❌ Критическая ошибка: {e}")
