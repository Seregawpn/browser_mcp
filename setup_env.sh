#!/bin/bash

echo "🔧 Настройка переменных окружения для Browser-Use"
echo "=================================================="

# Проверяем существующие переменные
echo "🔍 Проверяем существующие переменные окружения..."

if [ -n "$OPENAI_API_KEY" ]; then
    echo "✅ OPENAI_API_KEY уже установлен"
else
    echo "❌ OPENAI_API_KEY не найден"
fi

if [ -n "$ANTHROPIC_API_KEY" ]; then
    echo "✅ ANTHROPIC_API_KEY уже установлен"
else
    echo "❌ ANTHROPIC_API_KEY не найден"
fi

if [ -n "$GOOGLE_API_KEY" ]; then
    echo "✅ GOOGLE_API_KEY уже установлен"
else
    echo "❌ GOOGLE_API_KEY не найден"
fi

echo ""
echo "💡 Для установки переменных окружения выполните:"
echo ""
echo "# OpenAI"
echo "export OPENAI_API_KEY='your_openai_api_key_here'"
echo ""
echo "# Anthropic"
echo "export ANTHROPIC_API_KEY='your_anthropic_api_key_here'"
echo ""
echo "# Google"
echo "export GOOGLE_API_KEY='your_google_api_key_here'"
echo ""
echo "🔗 Или добавьте их в ~/.zshrc для постоянного хранения"
echo ""

# Проверяем наличие .env файла
if [ -f ".env" ]; then
    echo "✅ Файл .env найден"
    echo "📋 Содержимое (без показа ключей):"
    grep -v "KEY=" .env | grep -v "^#" || echo "   (пустые строки или комментарии)"
else
    echo "❌ Файл .env не найден"
    echo "💡 Создайте файл .env с вашими API ключами"
fi

echo ""
echo "🚀 После настройки API ключей запустите:"
echo "   ~/.pyenv/versions/3.12.7/bin/python advanced_example.py"

