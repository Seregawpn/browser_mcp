#!/usr/bin/env python3
"""
🌐 Browser Default Configuration
Системный Chrome настроен как браузер по умолчанию
"""

from browser_use import BrowserProfile

# 🎯 Профиль для системного Chrome
chrome_profile = BrowserProfile(
    browser_path="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    headless=False,  # Показываем браузер
    args=[
        "--no-sandbox",
        "--disable-dev-shm-usage",
        "--disable-web-security",
        "--disable-features=VizDisplayCompositor"
    ],
    viewport={'width': 1280, 'height': 720},
    user_agent="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
)

# 🚀 Функция для создания агента с Chrome по умолчанию
def create_chrome_agent(task, llm, **kwargs):
    """Создает агента с Chrome по умолчанию"""
    from browser_use import Agent
    
    # Объединяем переданные параметры с нашими настройками
    agent_kwargs = {
        'task': task,
        'llm': llm,
        'browser_profile': chrome_profile,
        **kwargs
    }
    
    return Agent(**agent_kwargs)

# 💡 Пример использования:
# from browser_use import ChatGoogle
# from browser_default import create_chrome_agent
# 
# llm = ChatGoogle(model="gemini-2.5-flash")
# agent = create_chrome_agent("Открой Google", llm)
# await agent.run()
