"""
main.py - 优里对话机器人 命令行主程序
"""

import random
import memory
from config import REPLIES
from camera import check_camera_face
from dialogue import yuri_think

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
            you = input("你：")
            
            # ===== 摄像头交互 =====
            if "看看我" in you or "摄像头" in you:
                print("[系统] 优里正在凝视屏幕...")
                
                vision_result = check_camera_face()
                reply = yuri_think(you, vision_desc=vision_result)
                
                # 批量记录对话
                memory.add_user_message(you)
                memory.add_assistant_message(reply)
                
                print(f"\033[95mYuri：{reply}\033[0m\n")
                continue
            
            # ===== 退出命令 =====
            if you.lower() == 'exit':
                print("Yuri：……（她轻轻合上书，抬头看了你一眼）下次来，我给你读一首艾米莉·狄金森的诗。")
                break
            
            # ===== 空输入跳过 =====
            if you.strip() == "":
                continue
            
            # ===== 常规对话 =====
            reply = yuri_think(you)
            
            # 记录对话
            memory.add_user_message(you)
            memory.add_assistant_message(reply)
            
            print(f"\033[95mYuri：{reply}\033[0m\n")
            
        except KeyboardInterrupt:
            print("\nYuri：……风把书页吹乱了。下次见。")
            break

if __name__ == "__main__":
    main()