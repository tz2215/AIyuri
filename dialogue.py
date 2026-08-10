import ollama
import random

MODEL_NAME = 'R4C3R/qwen2.5-coder-7b-instruct-heretic:q5_k_m'

# 【摸头场景专用回复库】
PET_REPLIES = [
    "（身体微微一僵，声音变得很小）……你、你怎么突然……我、我还没准备好……",
    "（脸红到耳根，往后缩了缩）唔…别、别这样摸我的头……我、我会没办法思考的……",
    "（愣住，书差点掉下去）诶？！……你、你干嘛……我、我不是小孩子了……",
    "（低头假装翻书，但手指停在原地没动）……你、你再这样……我、我今天就看不了书了……",
    "（整个人僵住，过了好几秒才小声开口）……你、你这样……我、我会当真的……",
]

def yuri_think(user_input, vision_desc=None):
    # 【硬性拦截】如果触发词包含“摸头”，直接返回预设模板
    if "摸头" in user_input or "摸了摸你的头" in user_input:
        return random.choice(PET_REPLIES)

    # 普通聊天模式（保持不变）
    system_prompt = (
        "你是优里，17岁的文学社女高中生。你内向害羞，说话轻声细语，偶尔会结巴。"
        "你正在和朋友聊天，语气温柔自然。"
    )
    if vision_desc:
        system_prompt += f" 你刚刚看到对方：{vision_desc}"

    messages = [
        {'role': 'system', 'content': system_prompt},
        {'role': 'user', 'content': user_input}
    ]

    try:
        response = ollama.chat(
            model=MODEL_NAME,
            messages=messages,
            options={'temperature': 0.7, 'num_predict': 120}
        )
        return response['message']['content']
    except Exception as e:
        print(f"[调试] 模型调用失败: {repr(e)}")
        return "唔…我、我刚才走神了……你说什么？"