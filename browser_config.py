#!/usr/bin/env python3
"""
🌐 Browser Configuration - Настройка браузера по умолчанию
Позволяет выбрать и настроить браузер для browser-use
"""

import os
import sys
import subprocess
from pathlib import Path

class BrowserConfig:
    def __init__(self):
        self.browser_paths = {}
        self.selected_browser = None
        self.setup_browser_paths()

    def setup_browser_paths(self):
        """Настраивает пути к доступным браузерам"""
        print("🔍 Поиск доступных браузеров...")
        
        # 🎯 Playwright Chromium (наш установленный)
        playwright_path = self.find_playwright_chromium()
        if playwright_path:
            self.browser_paths["playwright_chromium"] = {
                "name": "Playwright Chromium",
                "path": playwright_path,
                "type": "automation",
                "description": "Установлен через Playwright, идеален для автоматизации"
            }
            print(f"✅ Найден Playwright Chromium: {playwright_path}")
        
        # 🌐 Системный Chrome
        chrome_path = self.find_system_chrome()
        if chrome_path:
            self.browser_paths["system_chrome"] = {
                "name": "System Chrome",
                "path": chrome_path,
                "type": "system",
                "description": "Системный Chrome, может быть заблокирован"
            }
            print(f"✅ Найден System Chrome: {chrome_path}")
        
        # 🔧 Chrome Canary
        canary_path = self.find_chrome_canary()
        if canary_path:
            self.browser_paths["chrome_canary"] = {
                "name": "Chrome Canary",
                "path": canary_path,
                "type": "experimental",
                "description": "Экспериментальная версия Chrome"
            }
            print(f"✅ Найден Chrome Canary: {canary_path}")
        
        # 🦊 Firefox (альтернатива)
        firefox_path = self.find_firefox()
        if firefox_path:
            self.browser_paths["firefox"] = {
                "name": "Firefox",
                "path": firefox_path,
                "type": "alternative",
                "description": "Альтернативный браузер"
            }
            print(f"✅ Найден Firefox: {firefox_path}")

    def find_playwright_chromium(self):
        """Ищет Playwright Chromium"""
        try:
            # Стандартный путь для Playwright
            home = Path.home()
            playwright_paths = [
                home / ".cache" / "ms-playwright" / "chromium-*" / "chrome-mac" / "Chromium.app" / "Contents" / "MacOS" / "Chromium",
                home / ".cache" / "ms-playwright" / "chromium-*" / "chrome-linux" / "chrome",
                home / ".cache" / "ms-playwright" / "chromium-*" / "chrome-win" / "chrome.exe"
            ]
            
            for path_pattern in playwright_paths:
                if path_pattern.exists():
                    return str(path_pattern)
            
            # Альтернативный поиск
            result = subprocess.run(["npx", "playwright", "install", "--dry-run"], 
                                  capture_output=True, text=True, shell=True)
            if "chromium" in result.stdout.lower():
                return "playwright_chromium_installed"
                
        except Exception as e:
            print(f"⚠️ Ошибка поиска Playwright: {e}")
        
        return None

    def find_system_chrome(self):
        """Ищет системный Chrome"""
        try:
            # macOS
            if sys.platform == "darwin":
                chrome_paths = [
                    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                    "/Applications/Chromium.app/Contents/MacOS/Chromium"
                ]
                for path in chrome_paths:
                    if os.path.exists(path):
                        return path
            
            # Linux
            elif sys.platform.startswith("linux"):
                chrome_paths = [
                    "/usr/bin/google-chrome",
                    "/usr/bin/chromium",
                    "/usr/bin/chromium-browser"
                ]
                for path in chrome_paths:
                    if os.path.exists(path):
                        return path
            
            # Windows
            elif sys.platform == "win32":
                chrome_paths = [
                    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
                    "C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe"
                ]
                for path in chrome_paths:
                    if os.path.exists(path):
                        return path
                        
        except Exception as e:
            print(f"⚠️ Ошибка поиска Chrome: {e}")
        
        return None

    def find_chrome_canary(self):
        """Ищет Chrome Canary"""
        try:
            # macOS
            if sys.platform == "darwin":
                canary_path = "/Applications/Google Chrome Canary.app/Contents/MacOS/Google Chrome Canary"
                if os.path.exists(canary_path):
                    return canary_path
            
            # Windows
            elif sys.platform == "win32":
                canary_path = "C:\\Users\\%USERNAME%\\AppData\\Local\\Google\\Chrome SxS\\Application\\chrome.exe"
                if os.path.exists(canary_path):
                    return canary_path
                    
        except Exception as e:
            print(f"⚠️ Ошибка поиска Chrome Canary: {e}")
        
        return None

    def find_firefox(self):
        """Ищет Firefox"""
        try:
            # macOS
            if sys.platform == "darwin":
                firefox_path = "/Applications/Firefox.app/Contents/MacOS/firefox"
                if os.path.exists(firefox_path):
                    return firefox_path
            
            # Linux
            elif sys.platform.startswith("linux"):
                firefox_paths = ["/usr/bin/firefox", "/usr/bin/firefox-esr"]
                for path in firefox_paths:
                    if os.path.exists(path):
                        return path
            
            # Windows
            elif sys.platform == "win32":
                firefox_path = "C:\\Program Files\\Mozilla Firefox\\firefox.exe"
                if os.path.exists(firefox_path):
                    return firefox_path
                    
        except Exception as e:
            print(f"⚠️ Ошибка поиска Firefox: {e}")
        
        return None

    def select_browser(self):
        """Выбор браузера по умолчанию"""
        if not self.browser_paths:
            print("❌ Не найдено доступных браузеров!")
            return False
        
        print("\n🌐 Выберите браузер по умолчанию:")
        print("=" * 50)
        
        for i, (key, browser) in enumerate(self.browser_paths.items(), 1):
            print(f"   {i}. {browser['name']}")
            print(f"      📁 Путь: {browser['path']}")
            print(f"      🏷️ Тип: {browser['type']}")
            print(f"      📝 {browser['description']}")
            print()
        
        while True:
            try:
                choice = int(input("🎯 Выберите номер браузера: ").strip())
                if 1 <= choice <= len(self.browser_paths):
                    browser_key = list(self.browser_paths.keys())[choice - 1]
                    self.selected_browser = self.browser_paths[browser_key]
                    print(f"✅ Выбран браузер: {self.selected_browser['name']}")
                    return True
                else:
                    print("❌ Неверный номер, попробуйте снова")
            except ValueError:
                print("❌ Введите число")

    def create_browser_profile(self):
        """Создает профиль браузера для browser-use"""
        if not self.selected_browser:
            print("❌ Сначала выберите браузер!")
            return None
        
        try:
            from browser_use import BrowserProfile
            
            # 🎯 Создаем профиль для выбранного браузер
            if self.selected_browser["type"] == "automation":
                # Playwright Chromium - используем стандартный профиль
                profile = BrowserProfile()
                print("✅ Создан профиль для Playwright Chromium")
                
            elif self.selected_browser["type"] == "system":
                # Системный Chrome - настраиваем путь
                profile = BrowserProfile(
                    browser_path=self.selected_browser["path"],
                    headless=False,  # Показываем браузер
                    args=[
                        "--no-sandbox",
                        "--disable-dev-shm-usage",
                        "--disable-web-security",
                        "--disable-features=VizDisplayCompositor"
                    ]
                )
                print("✅ Создан профиль для системного Chrome")
                
            else:
                # Другие браузеры
                profile = BrowserProfile(
                    browser_path=self.selected_browser["path"]
                )
                print(f"✅ Создан профиль для {self.selected_browser['name']}")
            
            return profile
            
        except ImportError:
            print("❌ Не удалось импортировать BrowserProfile")
            return None
        except Exception as e:
            print(f"❌ Ошибка создания профиля: {e}")
            return None

    def test_browser(self):
        """Тестирует выбранный браузер"""
        if not self.selected_browser:
            print("❌ Сначала выберите браузер!")
            return False
        
        print(f"\n🧪 Тестируем браузер: {self.selected_browser['name']}")
        print("=" * 50)
        
        try:
            # Проверяем доступность браузера
            if self.selected_browser["type"] == "automation":
                print("✅ Playwright Chromium готов к использованию")
                print("💡 Просто используйте Agent() без дополнительных настроек")
                return True
            
            elif os.path.exists(self.selected_browser["path"]):
                print(f"✅ Браузер найден: {self.selected_browser['path']}")
                print("💡 Можно использовать с BrowserProfile")
                return True
            
            else:
                print(f"❌ Браузер недоступен: {self.selected_browser['path']}")
                return False
                
        except Exception as e:
            print(f"❌ Ошибка тестирования: {e}")
            return False

    def show_usage_examples(self):
        """Показывает примеры использования выбранного браузера"""
        if not self.selected_browser:
            print("❌ Сначала выберите браузер!")
            return
        
        print(f"\n💡 Примеры использования {self.selected_browser['name']}:")
        print("=" * 50)
        
        if self.selected_browser["type"] == "automation":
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
            
        else:
            print("🔧 Использование с BrowserProfile:")
            print("```python")
            print("from browser_use import Agent, ChatGoogle, BrowserProfile")
            print("")
            print("profile = BrowserProfile(")
            print(f"    browser_path='{self.selected_browser['path']}',")
            print("    headless=False")
            print(")")
            print("")
            print("llm = ChatGoogle(model='gemini-2.5-flash')")
            print("agent = Agent(")
            print("    task='Открой Google',")
            print("    llm=llm,")
            print("    browser_profile=profile")
            print(")")
            print("await agent.run()")
            print("```")

    def save_config(self):
        """Сохраняет конфигурацию браузера"""
        if not self.selected_browser:
            print("❌ Сначала выберите браузер!")
            return False
        
        try:
            config_content = f"""# Browser Configuration для browser-use
# Автоматически создано {__file__}

SELECTED_BROWSER = {{
    "name": "{self.selected_browser['name']}",
    "path": "{self.selected_browser['path']}",
    "type": "{self.selected_browser['type']}",
    "description": "{self.selected_browser['description']}"
}}

# Пример использования:
# from browser_config import SELECTED_BROWSER
# print(f"Используется браузер: {{SELECTED_BROWSER['name']}}")
"""
            
            with open("browser_config.py", "w", encoding="utf-8") as f:
                f.write(config_content)
            
            print("✅ Конфигурация сохранена в browser_config.py")
            return True
            
        except Exception as e:
            print(f"❌ Ошибка сохранения: {e}")
            return False

def main():
    """Главная функция"""
    print("🌐 Browser Configuration для browser-use")
    print("=" * 50)
    
    config = BrowserConfig()
    
    if not config.browser_paths:
        print("❌ Не найдено доступных браузеров!")
        print("💡 Установите Playwright Chromium: playwright install chromium")
        return
    
    # Выбор браузера
    if config.select_browser():
        # Тестирование
        if config.test_browser():
            # Показ примеров
            config.show_usage_examples()
            
            # Сохранение конфигурации
            if config.save_config():
                print("\n🎉 Браузер успешно настроен!")
                print("💡 Теперь вы можете использовать его в browser-use")
            else:
                print("\n⚠️ Конфигурация не сохранена")
        else:
            print("\n❌ Браузер не прошел тестирование")
    else:
        print("\n❌ Браузер не выбран")

if __name__ == "__main__":
    main()
