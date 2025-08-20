import asyncio
import os
from browser_use import Agent, ChatOpenAI

async def test_with_openai():
    """Тест с OpenAI API"""
    print("🔑 Тестируем с OpenAI...")
    
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ OPENAI_API_KEY не найден в переменных окружения")
        return False
    
    try:
        agent = Agent(
            task="Открой GitHub и найди количество звезд у репозитория browser-use",
            llm=ChatOpenAI(model="gpt-4o-mini"),
        )
        
        print("🤖 Агент создан, начинаем выполнение...")
        await agent.run()
        print("✅ OpenAI тест выполнен успешно!")
        return True
        
    except Exception as e:
        print(f"❌ Ошибка в OpenAI тесте: {e}")
        return False

async def test_with_anthropic():
    """Тест с Anthropic API"""
    print("\n🔑 Тестируем с Anthropic...")
    
    if not os.getenv("ANTHROPIC_API_KEY"):
        print("❌ ANTHROPIC_API_KEY не найден в переменных окружения")
        return False
    
    try:
        from browser_use import Anthropic
        agent = Agent(
            task="Открой GitHub и найди количество звезд у репозитория browser-use",
            llm=Anthropic(model="claude-3-5-sonnet-20241022"),
        )
        
        print("🤖 Агент создан, начинаем выполнение...")
        await agent.run()
        print("✅ Anthropic тест выполнен успешно!")
        return True
        
    except Exception as e:
        print(f"❌ Ошибка в Anthropic тесте: {e}")
        return False

async def test_with_google():
    """Тест с Google API"""
    print("\n🔑 Тестируем с Google...")
    
    if not os.getenv("GOOGLE_API_KEY"):
        print("❌ GOOGLE_API_KEY не найден в переменных окружения")
        return False
    
    try:
        from browser_use import GoogleGenAI
        agent = Agent(
            task="Открой GitHub и найди количество звезд у репозитория browser-use",
            llm=GoogleGenAI(model="gemini-1.5-pro"),
        )
        
        print("🤖 Агент создан, начинаем выполнение...")
        await agent.run()
        print("✅ Google тест выполнен успешно!")
        return True
        
    except Exception as e:
        print(f"❌ Ошибка в Google тесте: {e}")
        return False

async def main():
    """Основная функция"""
    print("🚀 Browser-Use Advanced Demo")
    print("=" * 50)
    
    # Проверяем доступные API ключи
    print("🔍 Проверяем доступные API ключи...")
    
    available_apis = []
    
    if os.getenv("OPENAI_API_KEY"):
        print("✅ OpenAI API ключ найден")
        available_apis.append("OpenAI")
    else:
        print("❌ OpenAI API ключ не найден")
    
    if os.getenv("ANTHROPIC_API_KEY"):
        print("✅ Anthropic API ключ найден")
        available_apis.append("Anthropic")
    else:
        print("❌ Anthropic API ключ не найден")
    
    if os.getenv("GOOGLE_API_KEY"):
        print("✅ Google API ключ найден")
        available_apis.append("Google")
    else:
        print("❌ Google API ключ не найден")
    
    if not available_apis:
        print("\n⚠️  Ни один API ключ не найден!")
        print("💡 Установите переменные окружения:")
        print("   export OPENAI_API_KEY='your_key'")
        print("   export ANTHROPIC_API_KEY='your_key'")
        print("   export GOOGLE_API_KEY='your_key'")
        return
    
    print(f"\n🎯 Доступные API: {', '.join(available_apis)}")
    
    # Запускаем тесты для доступных API
    results = []
    
    if "OpenAI" in available_apis:
        results.append(await test_with_openai())
    
    if "Anthropic" in available_apis:
        results.append(await test_with_anthropic())
    
    if "Google" in available_apis:
        results.append(await test_with_google())
    
    # Итоги
    print("\n" + "=" * 50)
    print("📊 ИТОГИ ТЕСТИРОВАНИЯ:")
    
    successful = sum(results)
    total = len(results)
    
    print(f"✅ Успешно: {successful}/{total}")
    print(f"❌ Ошибок: {total - successful}/{total}")
    
    if successful > 0:
        print("\n🎉 Browser-use работает отлично!")
        print("💡 Попробуйте создать свои задачи:")
        print("   - Поиск информации в интернете")
        print("   - Автоматизация веб-форм")
        print("   - Сбор данных с сайтов")
        print("   - E-commerce автоматизация")
    else:
        print("\n⚠️  Все тесты завершились с ошибками")
        print("🔧 Проверьте настройки и попробуйте снова")

if __name__ == "__main__":
    asyncio.run(main())

