# AI yuri

一个基于 Python 的角色扮演对话机器人，使用 TensorFlow 进行中文自然语言处理。

## 文件说明

| 文件 | 说明 |
|------|------|
| `main.py` | 主程序入口，命令行对话界面 |
| `config.py` | 环境变量、全局配置、预设回复模板 |
| `dialogue.py` | 对话逻辑，调用模型生成回复 |
| `memory.py` | 历史记忆管理，持久化对话记录 |
| `camera.py` | 摄像头人脸检测相关功能 |
| `deskpet.py` | 桌面宠物/助手核心逻辑 |
| `examples.py` | 示例对话数据 |
| `examples.json` | 示例对话 JSON 数据 |
| `yuri.png` | 角色立绘 |

## 依赖

- Python 3.x
- TensorFlow
- OpenCV（摄像头功能）
- 其他依赖见 `requirements.txt`（如需）

## 运行

```bash
python main.py
```

## 说明

- `yuri_memory.json` 为运行时记忆文件，不纳入版本控制
- `__pycache__/` 为 Python 缓存目录，不纳入版本控制
