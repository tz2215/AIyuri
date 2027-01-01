"""
memory.py - 历史对话记忆与告白状态持久化
"""

import json
import os

from config import MEMORY_FILE

# ===== 全局状态变量 =====
chat_history = []
confession_status = 0
last_emotion = "neutral"  # 追踪上一轮情绪 [flustered, caring, poetic, neutral]

# 历史记录上限，防止内存文件无限膨胀
MAX_HISTORY = 200


def _reset():
    global chat_history, confession_status, last_emotion
    chat_history = []
    confession_status = 0
    last_emotion = 'neutral'


def load_memory():
    global chat_history, confession_status, last_emotion
    _reset()
    if os.path.exists(MEMORY_FILE):
        try:
            with open(MEMORY_FILE, 'r', encoding='utf-8') as f:
                data = json.load(f)
                chat_history = data.get('history', [])
                confession_status = data.get('confession_status', 0)
                last_emotion = data.get('last_emotion', 'neutral')
        except (json.JSONDecodeError, OSError) as e:
            print(f"[警告] 记忆文件损坏或无法读取（{e}），已重置为空记忆")
            _reset()
    return chat_history, confession_status


def save_memory():
    data = {
        'history': chat_history,
        'confession_status': confession_status,
        'last_emotion': last_emotion,
    }
    try:
        with open(MEMORY_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except OSError as e:
        print(f"[警告] 记忆保存失败: {e}")


def add_user_message(content):
    chat_history.append({'role': 'user', 'content': content})
    _trim_and_save()


def add_assistant_message(content):
    chat_history.append({'role': 'assistant', 'content': content})
    _trim_and_save()


def _trim_and_save():
    # 超出上限时丢弃最早的消息
    if len(chat_history) > MAX_HISTORY:
        del chat_history[:len(chat_history) - MAX_HISTORY]
    save_memory()
