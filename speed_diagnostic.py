#!/usr/bin/env python3
"""
🔍 Speed Diagnostic Tool - Анализ проблем со скоростью browser-use
Помогает понять почему ассистент работает медленно
"""

import asyncio
import os
import sys
import time
import urllib.request
import socket
from datetime import datetime

def test_network_speed():
    """Тестирует скорость сети"""
    print("🌐 Тестирование сети...")
    print("=" * 40)
    
    # Тест DNS
    print("🔍 Тест DNS...")
    start_time = time.time()
    try:
        ip = socket.gethostbyname("www.google.com")
        dns_time = time.time() - start_time
        print(f"✅ DNS: {ip} за {dns_time:.3f} сек")
        
        if dns_time < 0.1:
            print("   🚀 Отлично! DNS работает мгновенно")
        elif dns_time < 0.5:
            print("   ⚡ Хорошо! DNS работает быстро")
        elif dns_time < 1.0:
            print("   ⚠️ Медленно! DNS работает с задержкой")
        else:
            print("   🐌 Очень медленно! Проблемы с DNS")
            
    except Exception as e:
        print(f"❌ DNS не работает: {e}")
        return False
    
    # Тест HTTP
    print("\n🔍 Тест HTTP...")
    start_time = time.time()
    try:
        response = urllib.request.urlopen("https://www.google.com", timeout=10)
        http_time = time.time() - start_time
        print(f"✅ HTTP: статус {response.status} за {http_time:.3f} сек")
        
        if http_time < 0.5:
            print("   🚀 Отлично! HTTP работает мгновенно")
        elif http_time < 1.0:
            print("   ⚡ Хорошо! HTTP работает быстро")
        elif http_time < 3.0:
            print("   ⚠️ Медленно! HTTP работает с задержкой")
        else:
            print("   🐌 Очень медленно! Проблемы с HTTP")
            
    except Exception as e:
        print(f"❌ HTTP не работает: {e}")
        return False
    
    # Тест Google API
    print("\n🔍 Тест Google API...")
    start_time = time.time()
    try:
        response = urllib.request.urlopen("https://generativelanguage.googleapis.com", timeout=10)
        api_time = time.time() - start_time
        print(f"✅ Google API: статус {response.status} за {api_time:.3f} сек")
        
        if api_time < 1.0:
            print("   🚀 Отлично! Google API доступен быстро")
        elif api_time < 3.0:
            print("   ⚡ Хорошо! Google API доступен")
        elif api_time < 5.0:
            print("   ⚠️ Медленно! Google API работает с задержкой")
        else:
            print("   🐌 Очень медленно! Проблемы с Google API")
            
    except Exception as e:
        print(f"❌ Google API недоступен: {e}")
        print("   💡 Возможно заблокирован или недоступен")
    
    return True

def test_api_keys():
    """Проверяет API ключи"""
    print("\n🔑 Проверка API ключей...")
    print("=" * 40)
    
    api_keys = {}
    
    # Gemini API
    gemini_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
    if gemini_key:
        api_keys["Gemini"] = "✅ Найден"
        print(f"✅ Gemini API: {gemini_key[:8]}...")
    else:
        api_keys["Gemini"] = "❌ Не найден"
        print("❌ Gemini API: не найден")
    
    # OpenAI API
    openai_key = os.getenv("OPENAI_API_KEY")
    if openai_key:
        api_keys["OpenAI"] = "✅ Найден"
        print(f"✅ OpenAI API: {openai_key[:8]}...")
    else:
        api_keys["OpenAI"] = "❌ Не найден"
        print("❌ OpenAI API: не найден")
    
    # Anthropic API
    anthropic_key = os.getenv("ANTHROPIC_API_KEY")
    if anthropic_key:
        api_keys["Anthropic"] = "✅ Найден"
        print(f"✅ Anthropic API: {anthropic_key[:8]}...")
    else:
        api_keys["Anthropic"] = "❌ Не найден"
        print("❌ Anthropic API: не найден")
    
    return api_keys

def analyze_browser_use_issues():
    """Анализирует проблемы browser-use"""
    print("\n🔍 Анализ проблем browser-use...")
    print("=" * 40)
    
    print("📋 Основные причины медленной работы:")
    print("   1. 🌐 Сетевые проблемы")
    print("   2. 🔒 API ограничения (rate limiting)")
    print("   3. ⏱️ Таймауты по умолчанию слишком малы")
    print("   4. 🔄 Множественные retry попытки")
    print("   5. 🚫 AFC ограничения (max remote calls: 10)")
    
    print("\n💡 AFC (Advanced Function Calling) ограничения:")
    print("   - 'AFC is enabled with max remote calls: 10'")
    print("   - Это означает что за один шаг можно выполнить максимум 10 действий")
    print("   - Если задача сложная, она разбивается на множество шагов")
    print("   - Каждый шаг требует нового вызова LLM")
    print("   - Каждый вызов LLM может занимать время")
    
    print("\n⚡ Решения для ускорения:")
    print("   1. Упростить задачу - разбить на более простые части")
    print("   2. Использовать flash_mode=True для быстрого режима")
    print("   3. Отключить use_thinking для экономии времени")
    print("   4. Уменьшить max_actions_per_step")
    print("   5. Использовать более быстрые модели (gemini-2.5-flash)")

def test_modified_version():
    """Тестирует модифицированную версию"""
    print("\n🧪 Тест модифицированной версии...")
    print("=" * 40)
    
    try:
        # Добавляем модифицированную версию в путь
        sys.path.insert(0, 'modified_browser_use')
        
        from modified_browser_use import Agent, ChatGoogle
        print("✅ Модифицированная версия доступна!")
        
        # Проверяем настройки
        llm = ChatGoogle(model="gemini-2.5-flash")
        print(f"📊 max_retries: {getattr(llm, 'max_retries', 'N/A')}")
        print(f"📊 retry_delay_base: {getattr(llm, 'retry_delay_base', 'N/A')}")
        print(f"📊 max_retry_delay: {getattr(llm, 'max_retry_delay', 'N/A')}")
        
        return True
        
    except ImportError as e:
        print(f"❌ Модифицированная версия недоступна: {e}")
        return False

def show_recommendations():
    """Показывает рекомендации по ускорению"""
    print("\n💡 Рекомендации по ускорению...")
    print("=" * 40)
    
    print("🚀 Немедленные действия:")
    print("   1. Запустите fast_browser_assistant.py")
    print("   2. Используйте простые задачи для начала")
    print("   3. Выберите модель gemini-2.5-flash")
    
    print("\n🔧 Технические оптимизации:")
    print("   1. Увеличьте таймауты: llm_timeout=300, step_timeout=600")
    print("   2. Включите flash_mode=True")
    print("   3. Отключите use_thinking=False")
    print("   4. Уменьшите max_actions_per_step=5")
    
    print("\n🌐 Сетевые оптимизации:")
    print("   1. Используйте стабильное интернет соединение")
    print("   2. Попробуйте VPN если API заблокирован")
    print("   3. Проверьте DNS настройки")
    
    print("\n📱 Альтернативы:")
    print("   1. Попробуйте OpenAI GPT-4o (обычно быстрее)")
    print("   2. Используйте Anthropic Claude")
    print("   3. Рассмотрите локальные модели")

def main():
    """Главная функция диагностики"""
    print("🔍 Speed Diagnostic Tool для browser-use")
    print("=" * 60)
    print(f"⏰ Время начала: {datetime.now()}")
    
    # Тест 1: Сеть
    network_ok = test_network_speed()
    
    # Тест 2: API ключи
    api_keys = test_api_keys()
    
    # Тест 3: Модифицированная версия
    modified_available = test_modified_version()
    
    # Анализ проблем
    analyze_browser_use_issues()
    
    # Рекомендации
    show_recommendations()
    
    # Итоговая оценка
    print("\n📊 ИТОГОВАЯ ОЦЕНКА СКОРОСТИ:")
    print("=" * 40)
    
    if network_ok and any(status == "✅ Найден" for status in api_keys.values()):
        if modified_available:
            print("🚀 Отлично! Все компоненты работают быстро")
            print("💡 Используйте fast_browser_assistant.py для максимальной скорости")
        else:
            print("⚡ Хорошо! Сеть и API работают")
            print("💡 Установите модифицированную версию для ускорения")
    elif not network_ok:
        print("🐌 Проблемы с сетью - основная причина медленной работы")
        print("💡 Исправьте интернет соединение")
    else:
        print("❌ Проблемы с API ключами")
        print("💡 Проверьте настройку переменных окружения")
    
    print(f"\n⏰ Время завершения: {datetime.now()}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Диагностика прервана пользователем")
    except Exception as e:
        print(f"\n❌ Критическая ошибка: {e}")
