"""
main.py - 优里对话机器人 命令行主程序
"""

import random

import memory
from config import REPLIES
from dialogue import yuri_think

# 摄像头为可选功能：缺少 opencv/deepface 时自动禁用
try:
    from camera import check_camera_face
except ImportError:
    check_camera_face = None


def handle_vision(you):
    """处理“看看我/摄像头”类输入，返回优里的回复"""
    if check_camera_face is None:
        return "唔…我这里好像没法打开摄像头（缺少 OpenCV/DeepFace 依赖），用眼睛看我就好了。"
    print("[系统] 优里正在凝视屏幕...")
    vision_result = check_camera_face()
    if vision_result is None:
        return "（眨了眨眼）刚刚没看清……你稍等两秒，再让我看一眼。"
    return yuri_think(you, vision_desc=vision_result)


def main():
    # 启动时加载历史记忆
    chat_history, confession_status = memory.load_memory()
    print(f"[调试] 已加载 {len(chat_history)} 条历史记忆，告白状态={confession_status}")

    print("\033[95m========================================\033[0m")
    print("\033[95m    💜  优里 (Yuri) 正在窗边看书  💜\033[0m")
    print("\033[95m    （输入 'exit' 可以合上书本）    \033[0m")
    print("\033[95m========================================\033[0m\n")

    print(f"Yuri：{random.choice(REPLIES['greeting'])}\n")

    while True:
        try:
            you = input("你：").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nYuri：……风把书页吹乱了。下次见。")
            break

        # ===== 退出命令 =====
        if you.lower() in ('exit', 'quit'):
            print("Yuri：……（她轻轻合上书，抬头看了你一眼）下次来，我给你读一首艾米莉·狄金森的诗。")
            break

        # ===== 空输入跳过 =====
        if not you:
            continue

        # ===== 常规对话（含摄像头交互） =====
        if "看看我" in you or "摄像头" in you:
            reply = handle_vision(you)
        else:
            reply = yuri_think(you)

        # 记录对话
        memory.add_user_message(you)
        memory.add_assistant_message(reply)

        print(f"\033[95mYuri：{reply}\033[0m\n")


if __name__ == "__main__":
    main()
