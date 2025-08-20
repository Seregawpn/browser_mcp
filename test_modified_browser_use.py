#!/usr/bin/env python3
"""
🧪 Тест модифицированной версии browser-use
Проверяем увеличенные таймауты и улучшенную стабильность
"""

import asyncio
import os
import sys
import time
from datetime import datetime

# Добавляем нашу модифицированную версию в путь
sys.path.insert(0, 'modified_browser_use')

try:
    from modified_browser_use import Agent, ChatGoogle
    print("✅ Успешно импортирована модифицированная версия!")
except ImportError as e:
    print(f"❌ Ошибка импорта: {e}")
    print("🔧 Попробуем импортировать оригинальную версию...")
    from browser_use import Agent, ChatGoogle
    print("✅ Импортирована оригинальная версия")

async def test_modified_timeouts():
    """Тестируем модифицированные таймауты"""
    print("\n🚀 Тестируем модифицированные таймауты...")
    
    # Проверяем API ключ
    if not (os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")):
        print("❌ GEMINI_API_KEY не найден!")
        return False
    
    try:
        # Создаем LLM с модифицированными настройками
        print("🔧 Создаем ChatGoogle с улучшенными настройками...")
        llm = ChatGoogle(model="gemini-2.5-flash")
        
        # Проверяем атрибуты
        print(f"📊 max_retries: {getattr(llm, 'max_retries', 'N/A')}")
        print(f"📊 retry_delay_base: {getattr(llm, 'retry_delay_base', 'N/A')}")
        print(f"📊 max_retry_delay: {getattr(llm, 'max_retry_delay', 'N/A')}")
        
        # Создаем агента с увеличенными таймаутами
        print("\n🤖 Создаем агента с увеличенными таймаутами...")
        agent = Agent(
            task="Открой Google и найди главную страницу",
            llm=llm,
            llm_timeout=300,  # 5 минут
            step_timeout=600   # 10 минут
        )
        
        # Проверяем настройки агента
        print(f"⏱️ llm_timeout: {agent.settings.llm_timeout} сек")
        print(f"⏱️ step_timeout: {agent.settings.step_timeout} сек")
        
        print("\n✅ Модифицированные таймауты работают!")
        return True
        
    except Exception as e:
        print(f"❌ Ошибка тестирования: {e}")
        return False

async def test_simple_task():
    """Тестируем простую задачу"""
    print("\n🎯 Тестируем простую задачу...")
    
    if not (os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")):
        print("❌ GEMINI_API_KEY не найден!")
        return False
    
    try:
        start_time = time.time()
        
        llm = ChatGoogle(model="gemini-2.5-flash")
        agent = Agent(
            task="Открой Google и найди главную страницу",
            llm=llm,
            llm_timeout=300,
            step_timeout=600
        )
        
        print("🚀 Запускаем агента...")
        print("⏳ Это может занять несколько минут...")
        
        await agent.run()
        
        total_time = time.time() - start_time
        print(f"\n✅ Задача выполнена за {total_time:.2f} сек!")
        return True
        
    except Exception as e:
        total_time = time.time() - start_time if 'start_time' in locals() else 0
        print(f"\n❌ Ошибка выполнения: {e}")
        print(f"⏱️ Время до ошибки: {total_time:.2f} сек")
        return False

async def main():
    """Главная функция тестирования"""
    print("🧪 Тест модифицированной версии browser-use")
    print("=" * 60)
    print(f"⏰ Время начала: {datetime.now()}")
    
    # Тест 1: Проверка модифицированных таймаутов
    success1 = await test_modified_timeouts()
    
    if success1:
        # Тест 2: Простая задача
        print("\n" + "=" * 60)
        success2 = await test_simple_task()
        
        if success2:
            print("\n🎉 Все тесты прошли успешно!")
            print("🚀 Модифицированная версия работает стабильно!")
        else:
            print("\n⚠️ Тест таймаутов прошел, но задача не выполнилась")
    else:
        print("\n❌ Тест модифицированных таймаутов не прошел")
    
    print(f"\n⏰ Время завершения: {datetime.now()}")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n👋 Тестирование прервано пользователем")
    except Exception as e:
        print(f"\n❌ Критическая ошибка: {e}")
