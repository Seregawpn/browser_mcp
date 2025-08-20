"""
🚀 Модифицированная версия browser-use с увеличенными таймаутами и улучшенной стабильностью

Основные улучшения:
- llm_timeout: 300 сек (было 60)
- step_timeout: 600 сек (было 180)  
- max_retries: 15 (было 10)
- Улучшенная retry логика для Google Gemini
- Лучшая обработка ошибок
"""

# Импортируем все из оригинальной библиотеки
from browser_use import *

# Переопределяем ключевые классы нашими модифицированными версиями
from .agent.views import AgentSettings
from .llm.google.chat import ChatGoogle

# Экспортируем модифицированные классы
__all__ = [
    'Agent',
    'AgentSettings', 
    'ChatGoogle',
    'ChatOpenAI',
    'ChatAnthropic',
    # ... все остальные экспорты из browser_use
]

# Версия модификации
__version__ = "0.1.0-modified"
__author__ = "Modified for better stability"
