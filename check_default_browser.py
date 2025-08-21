#!/usr/bin/env python3
"""
🔍 Check Default Browser - Проверка браузера по умолчанию
Показывает, какой браузер используется в browser-use
"""

import sys
import os

def check_default_browser():
    """Проверяет браузер по умолчанию"""
    print("🔍 Проверяем браузер по умолчанию в browser-use...")
    print("=" * 60)
    
    try:
        # Добавляем путь к модифицированной библиотеке
        sys.path.insert(0, 'modified_browser_use')
        
        # Импортируем необходимые модули
        from browser_use import Agent, ChatGoogle
        from browser_use.browser.session import DEFAULT_BROWSER_PROFILE
        
        print("✅ Успешно импортировали browser-use")
        print()
        
        # Проверяем DEFAULT_BROWSER_PROFILE
        print("🌐 DEFAULT_BROWSER_PROFILE:")
        print(f"   📁 Путь: {getattr(DEFAULT_BROWSER_PROFILE, 'browser_path', 'Не указан')}")
        print(f"   🎭 Headless: {getattr(DEFAULT_BROWSER_PROFILE, 'headless', 'Не указан')}")
        print(f"   📱 User Agent: {getattr(DEFAULT_BROWSER_PROFILE, 'user_agent', 'Не указан')}")
        print(f"   🖥️ Viewport: {getattr(DEFAULT_BROWSER_PROFILE, 'viewport', 'Не указан')}")
        print()
        
        # Проверяем, можем ли создать агента
        print("🧪 Тестируем создание агента...")
        
        # Создаем простой агент для проверки
        llm = ChatGoogle(model="gemini-2.5-flash")
        
        # Создаем агента БЕЗ указания browser_profile
        agent = Agent(
            task="Простая проверка",
            llm=llm
        )
        
        print("✅ Агент создан успешно!")
        print(f"   🆔 ID: {agent.id}")
        print(f"   🎯 Задача: {agent.task}")
        
        # Проверяем browser_profile агента
        if hasattr(agent, 'browser_profile'):
            print(f"   🌐 Browser Profile: {agent.browser_profile}")
        else:
            print("   🌐 Browser Profile: Не найден")
        
        # Проверяем browser_session
        if hasattr(agent, 'browser_session'):
            print(f"   🔗 Browser Session: {agent.browser_session}")
            if hasattr(agent.browser_session, 'browser_profile'):
                bp = agent.browser_session.browser_profile
                print(f"      📁 Путь: {getattr(bp, 'browser_path', 'Не указан')}")
                print(f"      🎭 Headless: {getattr(bp, 'headless', 'Не указан')}")
        else:
            print("   🔗 Browser Session: Не найден")
        
        print()
        print("🎉 Проверка завершена успешно!")
        
        return True
        
    except ImportError as e:
        print(f"❌ Ошибка импорта: {e}")
        print("💡 Убедитесь, что browser-use установлен")
        return False
        
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        return False

def show_browser_options():
    """Показывает варианты настройки браузера"""
    print("\n💡 Варианты настройки браузера по умолчанию:")
    print("=" * 60)
    
    print("1️⃣ 🎯 Playwright Chromium (текущий по умолчанию):")
    print("   ✅ Уже работает 'из коробки'")
    print("   ✅ Не требует дополнительных настроек")
    print("   ✅ Изолирован и безопасен")
    print("   📝 Просто используйте: Agent(task='...', llm=llm)")
    print()
    
    print("2️⃣ 🖥️ Системный Chrome:")
    print("   🔧 Требует настройки BrowserProfile")
    print("   📁 Укажите путь к Chrome")
    print("   ⚠️ Может быть заблокирован")
    print("   📝 Используйте: Agent(..., browser_profile=profile)")
    print()
    
    print("3️⃣ 🔬 Chrome Canary:")
    print("   🔧 Требует настройки BrowserProfile")
    print("   🚀 Экспериментальные функции")
    print("   ⚠️ Менее стабилен")
    print()
    
    print("4️⃣ 🦊 Firefox:")
    print("   🔧 Требует настройки BrowserProfile")
    print("   🌐 Альтернативный браузер")
    print("   📝 Поддерживается browser-use")

def main():
    """Главная функция"""
    print("🔍 Check Default Browser для browser-use")
    print("=" * 60)
    
    # Проверяем браузер по умолчанию
    if check_default_browser():
        # Показываем варианты настройки
        show_browser_options()
        
        print("\n🎯 Вывод:")
        print("   • Сейчас используется Playwright Chromium по умолчанию")
        print("   • Это встроенный браузер для автоматизации")
        print("   • Не требует дополнительных настроек")
        print("   • Можно изменить на любой другой браузер")
        
    else:
        print("\n❌ Не удалось проверить браузер по умолчанию")

if __name__ == "__main__":
    main()
