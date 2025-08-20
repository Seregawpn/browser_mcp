#!/usr/bin/env python3
"""
⚡ Speed Configuration - Экстремальные настройки скорости
Конфигурация для максимального ускорения browser-use
"""

# 🚀 ЭКСТРЕМАЛЬНЫЕ настройки скорости
ULTRA_FAST_CONFIG = {
    # Таймауты
    "llm_timeout": 30,        # 30 секунд для LLM
    "step_timeout": 45,       # 45 секунд для шага
    
    # Retry логика
    "max_retries": 1,         # Только 1 попытка
    "retry_delay_base": 0.1,  # 0.1 секунды задержка
    "max_retry_delay": 1.0,   # Максимум 1 секунда
    
    # Оптимизации агента
    "max_actions_per_step": 2,    # Максимум 2 действия за шаг
    "use_thinking": False,        # Отключен thinking
    "flash_mode": True,           # Flash режим
    "max_failures": 1,            # Максимум 1 ошибка
    "retry_delay": 1,             # 1 секунда задержки
    
    # Дополнительные ускорения
    "use_vision": False,          # Отключен vision
    "vision_detail_level": 'low', # Минимальный vision
    "max_history_items": 3,       # Только 3 элемента истории
    "include_recent_events": False, # Отключены события
    "preload": False,             # Отключена предзагрузка
    "validate_output": False,     # Отключена валидация
    "generate_gif": False,        # Отключены GIF
    "calculate_cost": False,      # Отключен подсчет стоимости
    "include_tool_call_examples": False, # Отключены примеры
    "display_files_in_done_text": False, # Отключено отображение файлов
    
    # Минимальные атрибуты DOM
    "include_attributes": ['id', 'class', 'text', 'href'],
    
    # Логирование
    "logging_level": "ERROR",     # Только ошибки
    "log_to_file": False,         # Не логировать в файл
}

# ⚡ БЫСТРЫЕ настройки (баланс скорости и надежности)
FAST_CONFIG = {
    # Таймауты
    "llm_timeout": 60,        # 1 минута для LLM
    "step_timeout": 90,       # 1.5 минуты для шага
    
    # Retry логика
    "max_retries": 3,         # 3 попытки
    "retry_delay_base": 0.5,  # 0.5 секунды задержка
    "max_retry_delay": 15.0,  # Максимум 15 секунд
    
    # Оптимизации агента
    "max_actions_per_step": 4,    # Максимум 4 действия за шаг
    "use_thinking": False,        # Отключен thinking
    "flash_mode": True,           # Flash режим
    "max_failures": 2,            # Максимум 2 ошибки
    "retry_delay": 3,             # 3 секунды задержки
    
    # Дополнительные ускорения
    "use_vision": True,           # Включен vision
    "vision_detail_level": 'low', # Низкий уровень vision
    "max_history_items": 10,      # 10 элементов истории
    "include_recent_events": False, # Отключены события
    "preload": False,             # Отключена предзагрузка
    "validate_output": False,     # Отключена валидация
    "generate_gif": False,        # Отключены GIF
    "calculate_cost": False,      # Отключен подсчет стоимости
    "include_tool_call_examples": False, # Отключены примеры
    "display_files_in_done_text": False, # Отключено отображение файлов
    
    # Атрибуты DOM
    "include_attributes": ['id', 'class', 'text', 'href', 'name', 'type'],
    
    # Логирование
    "logging_level": "WARNING",   # Предупреждения и ошибки
    "log_to_file": True,          # Логировать в файл
}

# 🎯 СТАНДАРТНЫЕ настройки (баланс скорости и функциональности)
STANDARD_CONFIG = {
    # Таймауты
    "llm_timeout": 120,       # 2 минуты для LLM
    "step_timeout": 180,      # 3 минуты для шага
    
    # Retry логика
    "max_retries": 5,         # 5 попыток
    "retry_delay_base": 1.0,  # 1 секунда задержка
    "max_retry_delay": 30.0,  # Максимум 30 секунд
    
    # Оптимизации агента
    "max_actions_per_step": 5,    # Максимум 5 действий за шаг
    "use_thinking": False,        # Отключен thinking
    "flash_mode": True,           # Flash режим
    "max_failures": 2,            # Максимум 2 ошибки
    "retry_delay": 5,             # 5 секунд задержки
    
    # Дополнительные ускорения
    "use_vision": True,           # Включен vision
    "vision_detail_level": 'auto', # Автоматический уровень vision
    "max_history_items": 20,      # 20 элементов истории
    "include_recent_events": False, # Отключены события
    "preload": False,             # Отключена предзагрузка
    "validate_output": False,     # Отключена валидация
    "generate_gif": False,        # Отключены GIF
    "calculate_cost": False,      # Отключен подсчет стоимости
    "include_tool_call_examples": False, # Отключены примеры
    "display_files_in_done_text": False, # Отключено отображение файлов
    
    # Атрибуты DOM
    "include_attributes": ['id', 'class', 'text', 'href', 'name', 'type', 'value', 'placeholder'],
    
    # Логирование
    "logging_level": "INFO",      # Информация, предупреждения и ошибки
    "log_to_file": True,          # Логировать в файл
}

def get_speed_config(speed_level="fast"):
    """
    Возвращает конфигурацию по уровню скорости
    
    Args:
        speed_level (str): "ultra_fast", "fast", "standard"
    
    Returns:
        dict: Конфигурация для указанного уровня скорости
    """
    configs = {
        "ultra_fast": ULTRA_FAST_CONFIG,
        "fast": FAST_CONFIG,
        "standard": STANDARD_CONFIG
    }
    
    return configs.get(speed_level, FAST_CONFIG)

def print_speed_comparison():
    """Печатает сравнение настроек скорости"""
    print("⚡ Сравнение настроек скорости:")
    print("=" * 60)
    
    print(f"{'Настройка':<25} {'ULTRA FAST':<12} {'FAST':<12} {'STANDARD':<12}")
    print("-" * 60)
    
    ultra = ULTRA_FAST_CONFIG
    fast = FAST_CONFIG
    standard = STANDARD_CONFIG
    
    print(f"{'llm_timeout':<25} {ultra['llm_timeout']:<12} {fast['llm_timeout']:<12} {standard['llm_timeout']:<12}")
    print(f"{'step_timeout':<25} {ultra['step_timeout']:<12} {fast['step_timeout']:<12} {standard['step_timeout']:<12}")
    print(f"{'max_retries':<25} {ultra['max_retries']:<12} {fast['max_retries']:<12} {standard['max_retries']:<12}")
    print(f"{'max_actions_per_step':<25} {ultra['max_actions_per_step']:<12} {fast['max_actions_per_step']:<12} {standard['max_actions_per_step']:<12}")
    print(f"{'use_vision':<25} {ultra['use_vision']:<12} {fast['use_vision']:<12} {standard['use_vision']:<12}")
    
    print("\n💡 Рекомендации:")
    print("   🚀 ULTRA FAST: Для простых задач (30 сек - 2 мин)")
    print("   ⚡ FAST: Для средних задач (1-3 минуты)")
    print("   ✅ STANDARD: Для сложных задач (2-5 минут)")

if __name__ == "__main__":
    print_speed_comparison()
