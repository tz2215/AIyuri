"""
config.py - 环境变量与全局常量
"""

import os

# ===== 屏蔽 TensorFlow 信息日志 =====
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'

# ===== 记忆文件路径 =====
MEMORY_FILE = 'yuri_memory.json'

# ===== 预设台词本（开场白） =====
REPLIES = {
    "greeting": [
        "啊，你来了。我正好读到一首关于星空的诗……要一起看看吗？",
        "欢迎回来。书页间的玫瑰书签，就像此、此刻的你一样珍贵……。",
    ],
}