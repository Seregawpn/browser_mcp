#!/usr/bin/env python3
"""
🌐 Browser Default Config - Настройка браузера по умолчанию
Позволяет установить браузер по умолчанию для всех агентов
"""

import os
import sys
from pathlib import Path

# 🎯 Добавляем путь к модифицированной библиотеке
sys.path.insert(0, 'modified_browser_use')

try:
    from browser_use import BrowserProfile
    from browser_use.browser.session import DEFAULT_BROWSER_PROFILE
except ImportError:
    print("❌ Не удалось импортировать browser-use")
    sys.exit(1)

class BrowserDefaultConfig:
    """Конфигурация браузера по умолчанию"""
    
    def __init__(self):
        self.config_file = "browser_default.py"
        self.current_browser = None
        self.load_current_config()
    
    def load_current_config(self):
        """Загружает текущую конфигурацию"""
        try:
            if os.path.exists(self.config_file):
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                    if 'chrome_profile' in content:
                        self.current_browser = "system_chrome"
                    elif 'firefox_profile' in content:
                        self.current_browser = "firefox"
                    else:
                        self.current_browser = "playwright_chromium"
            else:
                self.current_browser = "playwright_chromium"
        except Exception as e:
            print(f"⚠️ Ошибка загрузки конфигурации: {e}")
            self.current_browser = "playwright_chromium"
    
    def show_current_config(self):
        """Показывает текущую конфигурацию"""
        print("🔍 Текущая конфигурация браузера по умолчанию:")
        print("=" * 50)
        
        if self.current_browser == "playwright_chromium":
            print("🎯 Playwright Chromium (встроенный)")
            print("   ✅ Автоматически используется")
            print("   ✅ Не требует дополнительных настроек")
            print("   ✅ Изолирован и безопасен")
            
        elif self.current_browser == "system_chrome":
            print("🖥️ Системный Chrome")
            print("   🔧 Настроен через BrowserProfile")
            print("   📁 Путь: /Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
            print("   ⚠️ Может быть заблокирован")
            
        elif self.current_browser == "firefox":
            print("🦊 Firefox")
            print("   🔧 Настроен через BrowserProfile")
            print("   📁 Путь: /Applications/Firefox.app/Contents/MacOS/firefox")
            
        print()
    
    def create_chrome_default(self):
        """Создает конфигурацию для Chrome по умолчанию"""
        print("🖥️ Настраиваем системный Chrome по умолчанию...")
        
        config_content = '''#!/usr/bin/env python3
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
'''
        
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                f.write(config_content)
            
            self.current_browser = "system_chrome"
            print("✅ Chrome настроен как браузер по умолчанию!")
            print("💡 Теперь используйте: from browser_default import create_chrome_agent")
            
        except Exception as e:
            print(f"❌ Ошибка создания конфигурации: {e}")
    
    def create_firefox_default(self):
        """Создает конфигурацию для Firefox по умолчанию"""
        print("🦊 Настраиваем Firefox по умолчанию...")
        
        config_content = '''#!/usr/bin/env python3
"""
🌐 Browser Default Configuration
Firefox настроен как браузер по умолчанию
"""

from browser_use import BrowserProfile

# 🎯 Профиль для Firefox
firefox_profile = BrowserProfile(
    browser_path="/Applications/Firefox.app/Contents/MacOS/firefox",
    headless=False,  # Показываем браузер
    args=[
        "--no-remote",
        "--new-instance"
    ],
    viewport={'width': 1280, 'height': 720}
)

# 🚀 Функция для создания агента с Firefox по умолчанию
def create_firefox_agent(task, llm, **kwargs):
    """Создает агента с Firefox по умолчанию"""
    from browser_use import Agent
    
    # Объединяем переданные параметры с нашими настройками
    agent_kwargs = {
        'task': task,
        'llm': llm,
        'browser_profile': firefox_profile,
        **kwargs
    }
    
    return Agent(**agent_kwargs)

# 💡 Пример использования:
# from browser_use import ChatGoogle
# from browser_default import create_firefox_agent
# 
# llm = ChatGoogle(model="gemini-2.5-flash")
# agent = create_firefox_agent("Открой Google", llm)
# await agent.run()
'''
        
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                f.write(config_content)
            
            self.current_browser = "firefox"
            print("✅ Firefox настроен как браузер по умолчанию!")
            print("💡 Теперь используйте: from browser_default import create_firefox_agent")
            
        except Exception as e:
            print(f"❌ Ошибка создания конфигурации: {e}")
    
    def reset_to_playwright(self):
        """Возвращает Playwright Chromium по умолчанию"""
        print("🎯 Возвращаем Playwright Chromium по умолчанию...")
        
        try:
            if os.path.exists(self.config_file):
                os.remove(self.config_file)
                print("✅ Файл конфигурации удален")
            
            self.current_browser = "playwright_chromium"
            print("✅ Playwright Chromium снова используется по умолчанию!")
            print("💡 Просто используйте: Agent(task='...', llm=llm)")
            
        except Exception as e:
            print(f"❌ Ошибка сброса: {e}")
    
    def show_usage_examples(self):
        """Показывает примеры использования"""
        print("\n💡 Примеры использования:")
        print("=" * 50)
        
        if self.current_browser == "playwright_chromium":
            print("🚀 Простое использование (Playwright Chromium):")
            print("```python")
            print("from browser_use import Agent, ChatGoogle")
            print("")
            print("llm = ChatGoogle(model='gemini-2.5-flash')")
            print("agent = Agent(")
            print("    task='Открой Google',")
            print("    llm=llm")
            print(")")
            print("await agent.run()")
            print("```")
            
        elif self.current_browser == "system_chrome":
            print("🔧 Использование с Chrome по умолчанию:")
            print("```python")
            print("from browser_use import ChatGoogle")
            print("from browser_default import create_chrome_agent")
            print("")
            print("llm = ChatGoogle(model='gemini-2.5-flash')")
            print("agent = create_chrome_agent(")
            print("    task='Открой Google',")
            print("    llm=llm")
            print(")")
            print("await agent.run()")
            print("```")
            
        elif self.current_browser == "firefox":
            print("🔧 Использование с Firefox по умолчанию:")
            print("```python")
            print("from browser_use import ChatGoogle")
            print("from browser_default import create_firefox_agent")
            print("")
            print("llm = ChatGoogle(model='gemini-2.5-flash')")
            print("agent = create_firefox_agent(")
            print("    task='Открой Google',")
            print("    llm=llm")
            print(")")
            print("await agent.run()")
            print("```")

def main():
    """Главная функция"""
    print("🌐 Browser Default Configuration")
    print("=" * 50)
    
    config = BrowserDefaultConfig()
    
    while True:
        print("\n🎯 Выберите действие:")
        print("1. Показать текущую конфигурацию")
        print("2. Настроить Chrome по умолчанию")
        print("3. Настроить Firefox по умолчанию")
        print("4. Вернуть Playwright Chromium по умолчанию")
        print("5. Показать примеры использования")
        print("0. Выход")
        
        try:
            choice = input("\n🎯 Выберите номер: ").strip()
            
            if choice == "1":
                config.show_current_config()
                
            elif choice == "2":
                config.create_chrome_default()
                
            elif choice == "3":
                config.create_firefox_default()
                
            elif choice == "4":
                config.reset_to_playwright()
                
            elif choice == "5":
                config.show_usage_examples()
                
            elif choice == "0":
                print("👋 До свидания!")
                break
                
            else:
                print("❌ Неверный выбор, попробуйте снова")
                
        except KeyboardInterrupt:
            print("\n👋 До свидания!")
            break
        except Exception as e:
            print(f"❌ Ошибка: {e}")

if __name__ == "__main__":
    main()
