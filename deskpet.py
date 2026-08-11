import sys
import random
import threading
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QPushButton, 
                             QVBoxLayout, QHBoxLayout, QLineEdit, QSlider,
                             QMenu, QAction, QGridLayout, QSizePolicy)
from PyQt5.QtCore import Qt, QTimer, QPoint, pyqtSignal
from PyQt5.QtGui import QPixmap, QFont

from dialogue import yuri_think


class ZoomSlider(QWidget):
    """常驻右下角的缩放滑块控件"""
    valueChanged = pyqtSignal(int)
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.initUI()
        
    def initUI(self):
        self.setFixedSize(180, 44)
        self.setStyleSheet("""
            QWidget {
                background-color: rgba(240, 235, 225, 240);
                border: 2px solid rgba(180, 150, 170, 200);
                border-radius: 22px;
            }
        """)
        
        layout = QHBoxLayout(self)
        layout.setContentsMargins(10, 4, 10, 4)
        layout.setSpacing(6)
        
        minus_label = QLabel("−")
        minus_label.setFont(QFont("Microsoft YaHei", 14))
        minus_label.setStyleSheet("color: #281928;")
        layout.addWidget(minus_label)
        
        self.slider = QSlider(Qt.Horizontal)
        self.slider.setRange(40, 160)
        self.slider.setValue(100)
        self.slider.setStyleSheet("""
            QSlider::groove:horizontal {
                height: 6px;
                background: rgba(180, 150, 170, 150);
                border-radius: 3px;
            }
            QSlider::handle:horizontal {
                background: rgba(150, 120, 170, 200);
                width: 16px;
                height: 16px;
                margin: -5px 0;
                border-radius: 8px;
            }
            QSlider::handle:horizontal:hover {
                background: rgba(130, 100, 150, 230);
            }
        """)
        self.slider.valueChanged.connect(self.valueChanged.emit)
        layout.addWidget(self.slider)
        
        plus_label = QLabel("+")
        plus_label.setFont(QFont("Microsoft YaHei", 14))
        plus_label.setStyleSheet("color: #281928;")
        layout.addWidget(plus_label)
    
    def setValue(self, value):
        self.slider.setValue(value)
    
    def value(self):
        return self.slider.value()


class YuriDesktop(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
        self.initVars()
        self.setupPetReplies()

    def initUI(self):
        self.setWindowTitle("优里 · 桌宠")
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.base_width = 280
        self.base_height = 400
        self.setFixedSize(self.base_width, self.base_height)

        self.font = QFont("Microsoft YaHei", 12)
        self.bubble_font = QFont("Microsoft YaHei", 11)
        self.input_font = QFont("Microsoft YaHei", 13)

        self.main_grid = QGridLayout(self)
        self.main_grid.setContentsMargins(0, 0, 0, 0)
        self.main_grid.setSpacing(0)

        self.pet_label = QLabel(self)
        self.pet_label.setAlignment(Qt.AlignCenter)
        self.pet_label.setStyleSheet("background: transparent;")
        self.load_pet_image(scale=1.0)
        self.main_grid.addWidget(self.pet_label, 0, 0, 1, 1)

        self.bubble_label = QLabel(self)
        self.bubble_label.setWordWrap(True)
        self.bubble_label.setAlignment(Qt.AlignLeft | Qt.AlignTop)
        self.bubble_label.setStyleSheet("""
            QLabel {
                background-color: rgba(255, 245, 235, 240);
                border: 2px solid rgba(180, 150, 170, 200);
                border-radius: 16px;
                padding: 12px 16px;
                color: #281928;
                font-size: 12px;
                max-width: 200px;
            }
        """)
        self.bubble_label.hide()
        self.main_grid.addWidget(self.bubble_label, 0, 0, alignment=Qt.AlignTop | Qt.AlignLeft)
        self.main_grid.setContentsMargins(15, 15, 0, 0)

        control_widget = QWidget(self)
        control_widget.setStyleSheet("background: transparent;")
        control_layout = QHBoxLayout(control_widget)
        control_layout.setContentsMargins(12, 0, 12, 12)
        control_layout.setSpacing(8)

        self.input_box = QLineEdit(control_widget)
        self.input_box.setPlaceholderText("说点什么吧…")
        self.input_box.setFont(self.input_font)
        self.input_box.setStyleSheet("""
            QLineEdit {
                background-color: rgba(245, 240, 230, 220);
                border: 2px solid rgba(180, 150, 170, 150);
                border-radius: 16px;
                padding: 8px 14px;
                color: #281928;
            }
            QLineEdit:focus {
                border-color: rgba(130, 100, 200, 200);
            }
        """)
        self.input_box.returnPressed.connect(self.send_message)
        self.input_box.hide()
        control_layout.addWidget(self.input_box)

        self.send_btn = QPushButton("发送", control_widget)
        self.send_btn.setFont(self.input_font)
        self.send_btn.setStyleSheet("""
            QPushButton {
                background-color: rgba(180, 150, 170, 200);
                color: white;
                border: none;
                border-radius: 14px;
                padding: 8px 16px;
            }
            QPushButton:hover { background-color: rgba(150, 120, 170, 220); }
            QPushButton:pressed { background-color: rgba(130, 100, 150, 230); }
        """)
        self.send_btn.clicked.connect(self.send_message)
        self.send_btn.hide()
        control_layout.addWidget(self.send_btn)

        self.zoom_slider = ZoomSlider(self)
        self.zoom_slider.valueChanged.connect(self.on_zoom_slider)
        self.zoom_slider.hide()
        control_layout.addWidget(self.zoom_slider)

        self.plus_btn = QPushButton("+", control_widget)
        self.plus_btn.setFixedSize(40, 40)
        self.plus_btn.setFont(QFont("Microsoft YaHei", 22, QFont.Bold))
        self.plus_btn.setStyleSheet("""
            QPushButton {
                background-color: rgba(255, 255, 255, 220);
                color: rgba(120, 100, 140, 200);
                border: 2px solid rgba(120, 100, 140, 150);
                border-radius: 20px;
            }
            QPushButton:hover {
                background-color: rgba(255, 240, 200, 230);
                border-color: rgba(120, 100, 140, 200);
            }
            QPushButton:pressed {
                background-color: rgba(200, 180, 190, 220);
            }
        """)
        self.plus_btn.clicked.connect(self.show_menu)
        control_layout.addWidget(self.plus_btn)

        self.main_grid.addWidget(control_widget, 1, 0, alignment=Qt.AlignBottom)
        self.main_grid.setRowStretch(0, 1)
        self.main_grid.setRowStretch(1, 0)

        self.menu = QMenu(self)
        self.menu.setStyleSheet("""
            QMenu {
                background-color: rgba(240, 235, 225, 240);
                border: 2px solid rgba(180, 150, 170, 200);
                border-radius: 12px;
                padding: 6px;
            }
            QMenu::item {
                padding: 8px 24px;
                border-radius: 8px;
                color: #281928;
            }
            QMenu::item:selected {
                background-color: rgba(200, 190, 180, 150);
            }
        """)
        self.chat_action = QAction("💬 聊天", self)
        self.chat_action.triggered.connect(self.toggle_chat)
        self.zoom_action = QAction("🔍 缩放", self)
        self.zoom_action.triggered.connect(self.toggle_zoom)
        self.exit_action = QAction("❌ 退出", self)
        self.exit_action.triggered.connect(QApplication.quit)
        self.menu.addAction(self.chat_action)
        self.menu.addAction(self.zoom_action)
        self.menu.addSeparator()
        self.menu.addAction(self.exit_action)

    def initVars(self):
        self.dragging = False
        self.drag_pos = QPoint()
        self.scale_factor = 1.0
        self.chat_visible = False
        self.is_processing = False
        self.bubble_timer = QTimer(self)
        self.bubble_timer.timeout.connect(self.hide_bubble)
        self.bubble_timer.setSingleShot(True)

    def setupPetReplies(self):
        self.pet_replies = [
            "（身体微微一僵）……你、你怎么突然……",
            "（脸红往后缩）唔…别、别这样摸我的头……",
            "（愣住，书差点掉了）诶？！……我不是小孩子了……",
            "（低头翻书，手指停住）……你、你再这样……我、我今天就看不了书了……",
            "（整个人僵住，小声开口）……你、你这样……我会当真的……"
        ]

    def load_pet_image(self, scale=1.0):
        try:
            pixmap = QPixmap("yuri.png")
            if not pixmap.isNull():
                w = int(pixmap.width() * scale * 0.75)
                h = int(pixmap.height() * scale * 0.75)
                max_w = self.width() - 40
                max_h = self.height() - 100
                if w > max_w:
                    w = max_w
                    h = int(w * (pixmap.height() / pixmap.width()))
                if h > max_h:
                    h = max_h
                    w = int(h * (pixmap.width() / pixmap.height()))
                scaled = pixmap.scaled(w, h, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                self.pet_label.setPixmap(scaled)
        except:
            pass

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            # 排除加号按钮、输入框和缩放滑块区域
            if (not self.plus_btn.geometry().contains(event.pos()) and 
                not self.input_box.geometry().contains(event.pos()) and
                not self.zoom_slider.geometry().contains(event.pos())):
                self.dragging = True
                self.drag_pos = event.globalPos() - self.frameGeometry().topLeft()
                if not self.is_processing:
                    self.trigger_pet_reply()

    def mouseMoveEvent(self, event):
        if self.dragging:
            self.move(event.globalPos() - self.drag_pos)

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.dragging = False

    def show_menu(self):
        pos = self.plus_btn.mapToGlobal(self.plus_btn.rect().topLeft())
        self.menu.exec_(pos - QPoint(0, self.menu.sizeHint().height() + 10))

    def toggle_chat(self):
        self.chat_visible = not self.chat_visible
        self.input_box.setVisible(self.chat_visible)
        self.send_btn.setVisible(self.chat_visible)
        if self.chat_visible:
            self.input_box.setFocus()

    def toggle_zoom(self):
        self.zoom_slider.setVisible(not self.zoom_slider.isVisible())

    def on_zoom_slider(self, value):
        self.scale_factor = value / 100.0
        # 同步缩放窗口和立绘，避免死区
        new_width = int(self.base_width * self.scale_factor)
        new_height = int(self.base_height * self.scale_factor)
        self.setFixedSize(new_width, new_height)
        self.resize(new_width, new_height)
        self.load_pet_image(self.scale_factor)

    def send_message(self):
        text = self.input_box.text().strip()
        if not text:
            return
        self.input_box.clear()
        self.show_bubble(f"我说：{text}")
        if not self.is_processing:
            self.is_processing = True
            def do_think():
                try:
                    reply = yuri_think(text)
                    self.show_bubble(reply)
                except Exception as e:
                    self.show_bubble(f"唔…我有点卡住了…{e}")
                finally:
                    self.is_processing = False
            threading.Thread(target=do_think, daemon=True).start()

    def trigger_pet_reply(self):
        self.is_processing = True
        def do_pet():
            reply = random.choice(self.pet_replies)
            self.show_bubble(reply)
            self.is_processing = False
        threading.Thread(target=do_pet, daemon=True).start()

    def show_bubble(self, text):
        self.bubble_label.setText(text)
        self.bubble_label.adjustSize()
        self.bubble_label.show()
        self.bubble_timer.start(3000)

    def hide_bubble(self):
        self.bubble_label.hide()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = YuriDesktop()
    window.show()
    sys.exit(app.exec_())