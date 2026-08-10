"""
camera.py - 摄像头检测与文学化表情描述
"""

import cv2
import time
import tempfile
import os
from deepface import DeepFace

_last_camera_call_time = 0

def check_camera_face():
    """拍照，分析表情，返回一段纯文学化描述（不带“我看到你”前缀）"""
    global _last_camera_call_time
    
    # 速率限制：2秒内不重复调用
    current_time = time.time()
    if current_time - _last_camera_call_time < 2.0:
        return None
    _last_camera_call_time = current_time
    
    cap = None
    try:
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            return "摄像头好像打不开……"
        
        ret, frame = cap.read()
        if not ret:
            return "眼前一片模糊……"
        
        temp_file = None
        try:
            with tempfile.NamedTemporaryFile(suffix='.jpg', delete=False) as tmp:
                cv2.imwrite(tmp.name, frame)
                temp_file = tmp.name
            
            result = DeepFace.analyze(
                img_path=temp_file,
                actions=['emotion'],
                enforce_detection=False
            )
            dominant_emotion = result[0]['dominant_emotion']
            
            emotion_to_vision = {
                'happy': "你嘴角微微上扬，像读到了一句喜欢的诗。",
                'sad': "你的眼神有些低垂，像在雨天的窗边发呆。",
                'angry': "你的眉头轻轻皱着，像在跟什么看不见的东西较劲。",
                'fear': "你的目光有些闪烁，像被惊起的飞鸟。",
                'surprise': "你的眼睛微微睁大，像看到了意料之外的词句。",
                'neutral': "你的表情平静，像翻开一本新书的第一页。",
                'disgust': "你轻轻撇了撇嘴，像对某一页内容不太满意。"
            }
            return emotion_to_vision.get(dominant_emotion, "你的表情让我有些读不太懂，但我想认真看看。")
            
        finally:
            if temp_file and os.path.exists(temp_file):
                try:
                    os.unlink(temp_file)
                except:
                    pass
                    
    except Exception as e:
        return f"唔…摄像头好像出了点小问题（{e}）"
    finally:
        if cap is not None:
            cap.release()