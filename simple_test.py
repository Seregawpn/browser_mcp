import asyncio
from browser_use import Agent

async def main():
    print("🚀 Тестируем browser-use...")
    
    # Проверяем импорт
    print("✅ browser-use успешно импортирован")
    
    # Показываем доступные модели
    print("\n📋 Доступные модели:")
    print("- OpenAI (gpt-4o-mini, gpt-4o, gpt-4-turbo)")
    print("- Anthropic (claude-3-5-sonnet, claude-3-opus)")
    print("- Google (gemini-1.5-pro, gemini-1.5-flash)")
    print("- Groq (llama-3.1-8b-instant, llama-3.1-70b-version)")
    print("- Ollama (локальные модели)")
    
    print("\n🔧 Для использования нужен API ключ в переменной окружения")
    print("Пример: export OPENAI_API_KEY='your_key_here'")
    
    print("\n💡 Примеры задач:")
    print("- 'Найди количество звезд у репозитория browser-use на GitHub'")
    print("- 'Заполни форму на сайте example.com'")
    print("- 'Собери информацию о погоде в Москве'")
    print("- 'Найди последние новости о ИИ'")

if __name__ == "__main__":
    asyncio.run(main())

