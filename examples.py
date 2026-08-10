"""
examples.py - 加载范例 + 优先级路由（工业化轻量版）
"""

import json
import random
from collections import OrderedDict

# ===== 加载范例库 =====
def load_examples():
    try:
        with open('examples.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print("[警告] 未找到 examples.json")
        return {}

EXAMPLES = load_examples()

# ===== 关键词映射（覆盖口语化变体） =====
KEYWORD_MAP = {
    # 夸奖（含变体）
    "可爱": "夸奖", "漂亮": "夸奖", "好看": "夸奖", "美": "夸奖",
    "真好": "夸奖", "好听": "夸奖", "讲得好": "夸奖",
    # 直球提问
    "认为": "直球提问", "觉得": "直球提问", "怎么样": "直球提问", "如何": "直球提问",
    # 告别
    "再见": "告别", "拜拜": "告别", "晚安": "告别", "回见": "告别",
    # 告白
    "喜欢": "告白", "男友": "告白", "在一起": "告白",
    # 接受告白
    "是的": "接受告白", "真的": "接受告白", "千真万确": "接受告白", 
    "当然": "接受告白", "确定": "接受告白",
    # 拒绝
    "算了": "拒绝帮助", "不用": "拒绝帮助", "下次": "拒绝帮助",
    # 故障
    "故障": "故障", "错误": "故障", "不行": "故障", "打不开": "故障", "异常": "故障",
    # 天气
    "下雨": "雨天", "暴雨": "雨天", "雨": "雨天",
    # 视觉
    "看看": "视觉",
    # 夜间
    "晚上": "晚上", "夜深了": "晚上", "半夜": "晚上",
    # 关怀（合并词根）
    "累": "情绪关怀", "疲惫": "情绪关怀", "心情": "情绪关怀", 
    "还好": "情绪关怀", "状态": "情绪关怀",
    # 文学（合并）
    "念诗": "文学分享", "推荐": "文学分享", "在读": "文学分享",
    "书": "文学分享", "诗": "文学分享", "诗句": "文学分享",
    # 存在
    "想什么": "存在确认", "看哪里": "存在确认", "等我": "存在确认"
}

# ===== 优先级列表（越靠前优先级越高，解决多意图冲突） =====
PRIORITY_ORDER = [
    "故障", "告白", "接受告白", "情绪关怀", 
    "夸奖", "文学分享", "存在确认", "告别", 
    "视觉", "雨天", "晚上", "直球提问", "拒绝帮助"
]

def get_best_examples(user_input):
    """
    1. 找出所有命中的分类
    2. 按优先级排序，取最高优先级的那一个
    3. 返回该分类下的所有范例（非随机），供上层选取第一条
    """
    matched_categories = set()
    for keyword, category in KEYWORD_MAP.items():
        if keyword in user_input:
            matched_categories.add(category)
    
    if not matched_categories:
        return EXAMPLES.get("default", [])
    
    # 按优先级排序
    for priority_cat in PRIORITY_ORDER:
        if priority_cat in matched_categories:
            # 返回优先级最高的分类的全部范例（让上层取第一条）
            return EXAMPLES.get(priority_cat, EXAMPLES.get("default", []))
    
    # 保底
    return EXAMPLES.get("default", [])