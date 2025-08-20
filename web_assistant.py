#!/usr/bin/env python3
"""
🌐 Web Browser Assistant - Веб-интерфейс для автоматизации браузера
Красивый веб-интерфейс для выполнения задач
"""

import asyncio
import os
import json
from flask import Flask, render_template, request, jsonify
from browser_use import Agent, ChatGoogle, ChatOpenAI, ChatAnthropic

app = Flask(__name__)

class WebBrowserAssistant:
    def __init__(self):
        self.available_models = {
            "gemini-2.5-flash": {"name": "Gemini 2.5 Flash", "class": ChatGoogle, "fast": True},
            "gemini-1.5-pro": {"name": "Gemini 1.5 Pro", "class": ChatGoogle, "fast": False},
            "gpt-4o": {"name": "OpenAI GPT-4o", "class": ChatOpenAI, "fast": False},
            "gpt-4o-mini": {"name": "OpenAI GPT-4o-mini", "class": ChatOpenAI, "fast": True},
            "claude-3-5-sonnet": {"name": "Anthropic Claude", "class": ChatAnthropic, "fast": True}
        }
        
        self.task_history = []
        self.current_task = None

    def check_api_keys(self):
        """Проверяет доступные API ключи"""
        available = {}
        
        if os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY"):
            available["gemini"] = "Google Gemini"
            
        if os.getenv("OPENAI_API_KEY"):
            available["openai"] = "OpenAI"
            
        if os.getenv("ANTHROPIC_API_KEY"):
            available["anthropic"] = "Anthropic"
        
        return available

    async def execute_task(self, task, model_name):
        """Выполняет задачу"""
        try:
            if model_name not in self.available_models:
                return {"success": False, "error": "Модель не найдена"}
            
            model_info = self.available_models[model_name]
            model_class = model_info["class"]
            
            # Создаем агента
            if model_class == ChatGoogle:
                llm = model_class(model=model_name)
            else:
                llm = model_class(model=model_name)
            
            agent = Agent(task=task, llm=llm)
            
            # Выполняем задачу
            await agent.run()
            
            # Сохраняем в историю
            self.task_history.append({
                "task": task,
                "model": model_name,
                "status": "success",
                "timestamp": asyncio.get_event_loop().time()
            })
            
            return {"success": True, "message": "Задача выполнена успешно!"}
            
        except Exception as e:
            error_msg = str(e)
            self.task_history.append({
                "task": task,
                "model": model_name,
                "status": "error",
                "error": error_msg,
                "timestamp": asyncio.get_event_loop().time()
            })
            
            return {"success": False, "error": error_msg}

# Создаем экземпляр ассистента
assistant = WebBrowserAssistant()

@app.route('/')
def index():
    """Главная страница"""
    api_keys = assistant.check_api_keys()
    return render_template('index.html', api_keys=api_keys, models=assistant.available_models)

@app.route('/api/execute', methods=['POST'])
def execute_task():
    """API для выполнения задачи"""
    data = request.get_json()
    task = data.get('task')
    model = data.get('model')
    
    if not task or not model:
        return jsonify({"success": False, "error": "Задача и модель обязательны"})
    
    # Запускаем задачу асинхронно
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    
    try:
        result = loop.run_until_complete(assistant.execute_task(task, model))
        return jsonify(result)
    finally:
        loop.close()

@app.route('/api/history')
def get_history():
    """API для получения истории задач"""
    return jsonify(assistant.task_history)

@app.route('/api/status')
def get_status():
    """API для получения статуса"""
    api_keys = assistant.check_api_keys()
    return jsonify({
        "api_keys": api_keys,
        "current_task": assistant.current_task,
        "total_tasks": len(assistant.task_history)
    })

if __name__ == '__main__':
    print("🌐 Запускаем Web Browser Assistant...")
    print("🔗 Откройте http://localhost:5000 в браузере")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
