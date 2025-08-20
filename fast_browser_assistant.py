#!/usr/bin/env python3
"""
🚀 FAST Browser Assistant - Оптимизированная версия для быстрого выполнения
Решает проблемы с долгим ожиданием и медленной работой
"""

import asyncio
import os
import sys
import logging
import time
from datetime import datetime

# Добавляем нашу модифицированную версию
sys.path.insert(0, 'modified_browser_use')

try:
    from modified_browser_use import Agent, ChatGoogle, ChatOpenAI, ChatAnthropic
    print("✅ Используем модифицированную версию с улучшениями!")
except ImportError:
    from browser_use import Agent, ChatGoogle, ChatOpenAI, ChatAnthropic
    print("⚠️ Используем оригинальную версию")

class FastBrowserAssistant:
    def __init__(self):
        self.setup_logging()
        
        # 🚀 ОПТИМИЗИРОВАННЫЕ модели для быстрой работы
        self.available_models = {
            "1": {"name": "Gemini 2.5 Flash (FAST)", "class": ChatGoogle, "model": "gemini-2.5-flash", "fast": True},
            "2": {"name": "Gemini 1.5 Pro (FAST)", "class": ChatGoogle, "model": "gemini-1.5-pro", "fast": True},
            "3": {"name": "OpenAI GPT-4o (FAST)", "class": ChatOpenAI, "model": "gpt-4o", "fast": True},
            "4": {"name": "OpenAI GPT-4o-mini (FAST)", "class": ChatOpenAI, "model": "gpt-4o-mini", "fast": True},
            "5": {"name": "Anthropic Claude (FAST)", "class": ChatAnthropic, "model": "claude-3-5-sonnet-20241022", "fast": True}
        }
        
        self.selected_model = None
        self.agent = None
        self.start_time = None

    def setup_logging(self):
        """Настраивает логирование"""
        os.makedirs('logs', exist_ok=True)
        
        logging.basicConfig(
            level=logging.INFO,  # Уменьшаем уровень для скорости
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(f'logs/fast_assistant_{datetime.now().strftime("%Y%m%d_%H%M%S")}.log'),
                logging.StreamHandler()
            ]
        )
        
        self.logger = logging.getLogger('FastBrowserAssistant')
        self.logger.info("🚀 Fast Browser Assistant запущен")

    def check_api_keys(self):
        """Проверяет API ключи"""
        self.logger.info("🔑 Проверяем API ключи...")
        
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
            return False
        
        self.logger.info(f"📊 Доступные провайдеры: {', '.join(available)}")
        return True

    def select_model(self):
        """Выбор модели ИИ"""
        self.logger.info("🧠 Выбор модели ИИ...")
        print("\n🚀 Выберите БЫСТРУЮ модель ИИ:")
        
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

    def create_optimized_agent(self, task):
        """Создает ОПТИМИЗИРОВАННОГО агента для быстрого выполнения"""
        self.logger.info(f"🚀 Создаем ОПТИМИЗИРОВАННОГО агента для: {task}")
        
        try:
            model_class = self.selected_model["class"]
            model_name = self.selected_model["model"]
            
            # 🚀 ОПТИМИЗИРОВАННЫЕ настройки для скорости
            if model_class == ChatGoogle:
                llm = model_class(
                    model=model_name,
                    # Уменьшаем retry для скорости
                    max_retries=5,  # Было 15, теперь 5
                    retry_delay_base=1.0,  # Было 2.0, теперь 1.0
                    max_retry_delay=30.0   # Было 120.0, теперь 30.0
                )
            else:
                llm = model_class(model=model_name)
            
            self.logger.info("✅ LLM создан с оптимизированными настройками")
            
            # 🚀 ОПТИМИЗИРОВАННЫЕ настройки агента для скорости
            self.agent = Agent(
                task=task,
                llm=llm,
                # Уменьшаем таймауты для быстрого выполнения
                llm_timeout=120,      # Было 300, теперь 120 сек (2 минуты)
                step_timeout=180,     # Было 600, теперь 180 сек (3 минуты)
                # Дополнительные оптимизации
                max_actions_per_step=5,  # Было 10, теперь 5
                use_thinking=False,      # Отключаем thinking для скорости
                flash_mode=True,         # Включаем flash режим
                max_failures=2,          # Было 3, теперь 2
                retry_delay=5            # Было 10, теперь 5
            )
            
            self.logger.info("✅ ОПТИМИЗИРОВАННЫЙ агент создан успешно")
            return True
            
        except Exception as e:
            self.logger.error(f"❌ Ошибка создания агента: {e}")
            print(f"❌ Ошибка создания агента: {e}")
            return False

    async def execute_task_fast(self, task):
        """Выполняет задачу БЫСТРО"""
        self.start_time = time.time()
        
        self.logger.info(f"🚀 БЫСТРОЕ выполнение задачи: {task}")
        print(f"\n🚀 БЫСТРОЕ выполнение задачи: {task}")
        print("=" * 60)
        
        if not self.create_optimized_agent(task):
            return False
        
        try:
            print("🤖 ОПТИМИЗИРОВАННЫЙ агент создан!")
            print("⚡ Начинаем БЫСТРОЕ выполнение...")
            print("⏳ Ожидаемое время: 1-3 минуты...")
            
            self.logger.info("🚀 Запускаем ОПТИМИЗИРОВАННОГО агента...")
            start_execution = time.time()
            
            await self.agent.run()
            
            execution_time = time.time() - start_execution
            total_time = time.time() - self.start_time
            
            self.logger.info(f"✅ Задача выполнена БЫСТРО!")
            self.logger.info(f"⏱️ Время выполнения: {execution_time:.2f} сек")
            self.logger.info(f"⏱️ Общее время: {total_time:.2f} сек")
            
            print(f"\n✅ Задача выполнена БЫСТРО за {total_time:.2f} сек!")
            return True
            
        except Exception as e:
            execution_time = time.time() - self.start_time if self.start_time else 0
            
            self.logger.error(f"❌ Ошибка выполнения: {e}")
            self.logger.error(f"⏱️ Время до ошибки: {execution_time:.2f} сек")
            
            print(f"\n❌ Ошибка выполнения: {e}")
            print(f"⏱️ Время до ошибки: {execution_time:.2f} сек")
            
            # 🔍 Диагностика проблем
            self.diagnose_speed_issues()
            return False

    def diagnose_speed_issues(self):
        """Диагностирует проблемы со скоростью"""
        print("\n🔍 Диагностика проблем со скоростью:")
        print("=" * 40)
        
        # Проверяем сеть
        print("🌐 Тестируем сеть...")
        try:
            import urllib.request
            import socket
            
            # Тест DNS
            try:
                socket.gethostbyname("www.google.com")
                print("✅ DNS работает быстро")
            except Exception as e:
                print(f"❌ DNS медленный: {e}")
            
            # Тест HTTP с таймаутом
            try:
                response = urllib.request.urlopen("https://www.google.com", timeout=5)
                print(f"✅ HTTP работает быстро, статус: {response.status}")
            except Exception as e:
                print(f"❌ HTTP медленный: {e}")
                
        except ImportError:
            print("⚠️ Не удалось протестировать сеть")
        
        # Рекомендации
        print("\n💡 Рекомендации для ускорения:")
        print("   1. Проверьте интернет соединение")
        print("   2. Используйте VPN если API заблокирован")
        print("   3. Попробуйте другую модель ИИ")
        print("   4. Уменьшите сложность задачи")

    def show_fast_examples(self):
        """Показывает БЫСТРЫЕ примеры задач"""
        examples = [
            "Открой Google и найди главную страницу",
            "Найди количество звезд у репозитория browser-use на GitHub",
            "Открой YouTube и найди главную страницу",
            "Найди погоду в Москве",
            "Открой Wikipedia и найди информацию о Python"
        ]
        
        print("\n⚡ БЫСТРЫЕ примеры задач (выполняются за 1-3 минуты):")
        for i, example in enumerate(examples, 1):
            print(f"   {i}. {example}")

    async def run(self):
        """Основной цикл FAST приложения"""
        self.logger.info("🚀 Fast Browser Assistant запущен")
        print("🚀 FAST Browser Assistant v3.0")
        print("=" * 50)
        print("⚡ ОПТИМИЗИРОВАН для БЫСТРОГО выполнения!")
        print("🎯 Решает проблемы с долгим ожиданием")
        
        if not self.check_api_keys():
            return
        
        self.select_model()
        
        while True:
            print("\n" + "=" * 50)
            print("🎯 Что вы хотите сделать?")
            print("   1. Выполнить задачу БЫСТРО")
            print("   2. Показать БЫСТРЫЕ примеры")
            print("   3. Сменить модель")
            print("   4. Диагностика скорости")
            print("   5. Выход")
            
            choice = input("\nВыберите действие: ").strip()
            
            if choice == "1":
                task = input("\n📝 Опишите задачу: ").strip()
                if task:
                    await self.execute_task_fast(task)
                else:
                    print("❌ Задача не введена")
                    
            elif choice == "2":
                self.show_fast_examples()
                
            elif choice == "3":
                if self.select_model():
                    self.logger.info("🔄 Модель изменена")
                
            elif choice == "4":
                self.diagnose_speed_issues()
                
            elif choice == "5":
                self.logger.info("👋 Завершение работы")
                print("\n👋 До свидания! Fast Browser Assistant завершает работу.")
                break
                
            else:
                print("❌ Неверный выбор")

async def main():
    """Главная функция"""
    assistant = FastBrowserAssistant()
    await assistant.run()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n👋 Приложение прервано пользователем")
    except Exception as e:
        print(f"\n❌ Критическая ошибка: {e}")
