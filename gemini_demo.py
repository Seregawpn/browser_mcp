#!/usr/bin/env python3
"""
🚀 Browser-Use + Google Gemini Demo
Демонстрация работы с Google Gemini API
"""

import asyncio
import os
from browser_use import Agent, GoogleGenAI

async def gemini_demo():
    """Демонстрация с Google Gemini"""
    print("🚀 Browser-Use + Google Gemini Demo")
    print("=" * 50)
    
    # Проверяем Google API ключ
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("❌ GOOGLE_API_KEY не найден!")
        print("💡 Установите переменную окружения:")
        print("   export GOOGLE_API_KEY='your_google_api_key_here'")
        print("\n🔗 Получить ключ можно на:")
        print("   https://makersuite.google.com/app/apikey")
        return
    
    print("✅ Google API ключ найден")
    print("🤖 Создаем агента с Gemini...")
    
    try:
        # Создаем агента с Gemini
        agent = Agent(
            task="Открой GitHub и найди количество звезд у репозитория browser-use",
            llm=GoogleGenAI(model="gemini-2.5-flash"),
        )
        
        print("📋 Задача:", agent.task)
        print("🧠 Модель: Gemini 1.5 Pro")
        print("🚀 Запускаем выполнение...")
        print("⏳ Это может занять несколько минут...")
        
        # Запускаем агента
        await agent.run()
        
        print("\n🎉 Задача выполнена успешно с Gemini!")
        print("💡 Попробуйте другие задачи:")
        print("   - 'Найди погоду в Сан-Франциско'")
        print("   - 'Собери новости о Google AI'")
        print("   - 'Найди информацию о TensorFlow'")
        
    except Exception as e:
        print(f"\n❌ Ошибка: {e}")
        print("\n🔧 Возможные решения:")
        print("   1. Проверьте Google API ключ")
        print("   2. Убедитесь, что ключ активен")
        print("   3. Проверьте квоты API")
        print("   4. Убедитесь, что Chromium установлен")

async def test_different_models():
    """Тест различных моделей Gemini"""
    print("\n🧪 Тестируем различные модели Gemini...")
    
    models = [
        "gemini-1.5-pro",
        "gemini-1.5-flash", 
        "gemini-1.5-pro-latest"
    ]
    
    for model in models:
        print(f"\n🔍 Тестируем модель: {model}")
        try:
            agent = Agent(
                task="Открой Google и найди главную страницу",
                llm=GoogleGenAI(model=model),
            )
            print(f"✅ Модель {model} работает")
        except Exception as e:
            print(f"❌ Модель {model}: {e}")

if __name__ == "__main__":
    asyncio.run(gemini_demo())
    # Раскомментируйте для тестирования разных моделей:
    # asyncio.run(test_different_models())
