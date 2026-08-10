"""
memory.py - 历史对话记忆与告白状态持久化
"""

import json
import os
from config import MEMORY_FILE

# ===== 全局状态变量 =====
chat_history = []
confession_status = 0
last_emotion = "neutral"  # 新增：追踪上一轮情绪 [flustered, caring, poetic, neutral]

# ===== 加载与保存 =====
def load_memory():
    global chat_history, confession_status, last_emotion
    if os.path.exists(MEMORY_FILE):
        try:
            with open(MEMORY_FILE, 'r', encoding='utf-8') as f:
                data = json.load(f)
                chat_history = data.get('history', [])
                confession_status = data.get('confession_status', 0)
                last_emotion = data.get('last_emotion', 'neutral')
                return chat_history, confession_status
        except:
            chat_history = []
            confession_status = 0
            last_emotion = 'neutral'
            return chat_history, confession_status
    else:
        chat_history = []
        confession_status = 0
        last_emotion = 'neutral'
        return chat_history, confession_status

def save_memory():
    data = {
        'history': chat_history,
        'confession_status': confession_status,
        'last_emotion': last_emotion  # 持久化情绪状态
    }
    with open(MEMORY_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def add_user_message(content):
    global chat_history
    chat_history.append({'role': 'user', 'content': content})
    save_memory()

def add_assistant_message(content):
    global chat_history
    chat_history.append({'role': 'assistant', 'content': content})
    save_memory()