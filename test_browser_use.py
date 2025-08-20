import asyncio
from dotenv import load_dotenv
load_dotenv()
from browser_use import Agent, ChatOpenAI

async def main():
    print("🚀 Запускаем browser-use агента...")
    
    # Создаем простую задачу для тестирования
    agent = Agent(
        task="Открой GitHub и найди количество звезд у репозитория browser-use",
        llm=ChatOpenAI(model="gpt-4o-mini"),
    )
    
    print("📋 Задача:", agent.task)
    print("🤖 Агент создан, начинаем выполнение...")
    
    try:
        await agent.run()
        print("✅ Задача выполнена успешно!")
    except Exception as e:
        print(f"❌ Ошибка: {e}")

if __name__ == "__main__":
    asyncio.run(main())

