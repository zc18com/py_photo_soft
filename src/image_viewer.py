from PyQt5.QtWidgets import (QLabel, QScrollArea, QWidget, QVBoxLayout, 
                             QPushButton, QHBoxLayout, QSlider, QFrame, QMainWindow)
from PyQt5.QtCore import Qt, QTimer, QPoint
from PyQt5.QtGui import QPixmap, QImage, QPainter, QTransform
from PIL import Image

class FullscreenWindow(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowFlags(Qt.Window | Qt.FramelessWindowHint)
        self.setStyleSheet('background-color: black;')
        
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setAlignment(Qt.AlignCenter)
        self.scroll_area.setStyleSheet('background-color: black; border: none;')
        
        self.image_label = QLabel()
        self.image_label.setAlignment(Qt.AlignCenter)
        self.image_label.setStyleSheet('background-color: black;')
        
        self.scroll_area.setWidget(self.image_label)
        self.setCentralWidget(self.scroll_area)
        
        self.control_panel = QFrame()
        self.control_panel.setStyleSheet('''
            QFrame {
                background-color: rgba(0, 0, 0, 200);
                border-radius: 10px;
            }
            QPushButton {
                background-color: #555;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #666;
            }
        ''')
        
        control_layout = QHBoxLayout(self.control_panel)
        control_layout.setContentsMargins(10, 5, 10, 5)
        
        self.prev_btn = QPushButton('上一张')
        control_layout.addWidget(self.prev_btn)
        
        self.next_btn = QPushButton('下一张')
        control_layout.addWidget(self.next_btn)
        
        control_layout.addStretch()
        
        self.zoom_in_btn = QPushButton('放大')
        control_layout.addWidget(self.zoom_in_btn)
        
        self.zoom_out_btn = QPushButton('缩小')
        control_layout.addWidget(self.zoom_out_btn)
        
        self.fit_btn = QPushButton('适应')
        control_layout.addWidget(self.fit_btn)
        
        control_layout.addStretch()
        
        self.rotate_left_btn = QPushButton('左转')
        control_layout.addWidget(self.rotate_left_btn)
        
        self.rotate_right_btn = QPushButton('右转')
        control_layout.addWidget(self.rotate_right_btn)
        
        control_layout.addStretch()
        
        self.slideshow_btn = QPushButton('幻灯片')
        control_layout.addWidget(self.slideshow_btn)
        
        self.close_btn = QPushButton('关闭')
        control_layout.addWidget(self.close_btn)
        
        self.control_panel.hide()
        
    def set_image(self, pixmap):
        self.image_label.setPixmap(pixmap)
        self.image_label.resize(pixmap.size())
        
    def show_panel(self):
        self.control_panel.show()
        self.control_panel.move(20, 20)
        self.control_panel.raise_()
        
    def hide_panel(self):
        self.control_panel.hide()
        
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            if not self.control_panel.geometry().contains(event.pos()):
                if self.parent():
                    self.parent().next_image()
        super().mousePressEvent(event)
        
    def mouseDoubleClickEvent(self, event):
        if event.button() == Qt.LeftButton:
            if self.parent():
                self.parent().exit_fullscreen()
        super().mouseDoubleClickEvent(event)
        
    def wheelEvent(self, event):
        if self.parent():
            if event.angleDelta().y() > 0:
                self.parent().zoom_in()
            else:
                self.parent().zoom_out()
        super().wheelEvent(event)
        
    def resizeEvent(self, event):
        if self.parent():
            self.parent().fit_to_window()
        super().resizeEvent(event)
        
    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Escape:
            if self.parent():
                self.parent().exit_fullscreen()
        elif event.key() == Qt.Key_Left:
            if self.parent():
                self.parent().previous_image()
        elif event.key() == Qt.Key_Right:
            if self.parent():
                self.parent().next_image()
        elif event.key() == Qt.Key_Plus or event.key() == Qt.Key_Equal:
            if self.parent():
                self.parent().zoom_in()
        elif event.key() == Qt.Key_Minus:
            if self.parent():
                self.parent().zoom_out()
        elif event.key() == Qt.Key_F:
            if self.parent():
                self.parent().fit_to_window()
        super().keyPressEvent(event)

class ImageViewer(QScrollArea):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        self.current_image_path = None
        self.current_image = None
        self.scale_factor = 1.0
        self.rotation = 0
        self.slideshow_active = False
        self.slideshow_timer = QTimer()
        self.slideshow_timer.timeout.connect(self.next_slideshow_image)
        self.slideshow_images = []
        self.slideshow_index = 0
        
        self.fullscreen_window = FullscreenWindow(self)
        self.fullscreen_window.prev_btn.clicked.connect(self.previous_image)
        self.fullscreen_window.next_btn.clicked.connect(self.next_image)
        self.fullscreen_window.zoom_in_btn.clicked.connect(self.zoom_in)
        self.fullscreen_window.zoom_out_btn.clicked.connect(self.zoom_out)
        self.fullscreen_window.fit_btn.clicked.connect(self.fit_to_window)
        self.fullscreen_window.rotate_left_btn.clicked.connect(self.rotate_left)
        self.fullscreen_window.rotate_right_btn.clicked.connect(self.rotate_right)
        self.fullscreen_window.slideshow_btn.clicked.connect(self.toggle_slideshow)
        self.fullscreen_window.close_btn.clicked.connect(self.exit_fullscreen)
        
        self.init_ui()
        
    def init_ui(self):
        self.setWidgetResizable(True)
        self.setAlignment(Qt.AlignCenter)
        
        self.image_label = QLabel()
        self.image_label.setAlignment(Qt.AlignCenter)
        self.image_label.setStyleSheet('background-color: #333;')
        
        self.setWidget(self.image_label)
        
    def load_image(self, image_path):
        self.current_image_path = image_path
        try:
            with Image.open(image_path) as img:
                self.current_image = img.copy()
                self.rotation = 0
                self.scale_factor = 1.0
                self.display_image()
        except Exception as e:
            print(f'加载图片失败: {e}')
            
    def display_image(self):
        if self.current_image:
            if self.rotation != 0:
                img = self.current_image.rotate(self.rotation, expand=True)
            else:
                img = self.current_image
                
            img = img.convert('RGB')
            width, height = img.size
            data = img.tobytes('raw', 'RGB')
            qimage = QImage(data, width, height, width * 3, QImage.Format_RGB888)
            pixmap = QPixmap.fromImage(qimage)
            
            if self.scale_factor != 1.0:
                pixmap = pixmap.scaled(
                    int(pixmap.width() * self.scale_factor),
                    int(pixmap.height() * self.scale_factor),
                    Qt.KeepAspectRatio,
                    Qt.SmoothTransformation
                )
                
            self.image_label.setPixmap(pixmap)
            self.image_label.resize(pixmap.size())
            
            if self.fullscreen_window.isVisible():
                self.fullscreen_window.set_image(pixmap)
            
    def zoom_in(self):
        self.scale_factor *= 1.25
        self.display_image()
        
    def zoom_out(self):
        self.scale_factor /= 1.25
        self.display_image()
        
    def fit_to_window(self):
        if self.current_image:
            scroll_width = self.width() - 20
            scroll_height = self.height() - 20
            
            if self.rotation in [90, 270]:
                img_width = self.current_image.height
                img_height = self.current_image.width
            else:
                img_width = self.current_image.width
                img_height = self.current_image.height
                
            scale_x = scroll_width / img_width
            scale_y = scroll_height / img_height
            self.scale_factor = min(scale_x, scale_y)
            
            self.display_image()
            
    def rotate_left(self):
        self.rotation = (self.rotation - 90) % 360
        self.display_image()
        
    def rotate_right(self):
        self.rotation = (self.rotation + 90) % 360
        self.display_image()
        
    def previous_image(self):
        self.main_window.previous_image()
        
    def next_image(self):
        self.main_window.next_image()
        
    def toggle_fullscreen(self):
        if self.fullscreen_window.isVisible():
            self.exit_fullscreen()
        else:
            self.enter_fullscreen()
            
    def enter_fullscreen(self):
        self.fullscreen_window.showFullScreen()
        self.fullscreen_window.show_panel()
        self.fit_to_window()
        
    def exit_fullscreen(self):
        self.fullscreen_window.hide()
        self.fullscreen_window.hide_panel()
        self.stop_slideshow()
        
    def start_slideshow(self, images, start_index=0):
        self.slideshow_images = images
        self.slideshow_index = start_index
        self.slideshow_active = True
        self.enter_fullscreen()
        
        interval = self.main_window.config.get('slideshow_interval', 3) * 1000
        self.slideshow_timer.start(interval)
        
    def stop_slideshow(self):
        self.slideshow_active = False
        self.slideshow_timer.stop()
        
    def toggle_slideshow(self):
        if self.slideshow_active:
            self.stop_slideshow()
        else:
            if self.main_window.image_files:
                self.start_slideshow(
                    self.main_window.image_files,
                    self.main_window.current_image_index
                )
                
    def next_slideshow_image(self):
        if self.slideshow_images:
            self.slideshow_index = (self.slideshow_index + 1) % len(self.slideshow_images)
            image_path = self.slideshow_images[self.slideshow_index]
            self.load_image(image_path)
            index = self.main_window.image_files.index(image_path)
            self.main_window.load_image(index)
            
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            if self.fullscreen_window.isVisible():
                if not self.fullscreen_window.control_panel.geometry().contains(event.pos()):
                    self.next_image()
        super().mousePressEvent(event)
        
    def mouseDoubleClickEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.toggle_fullscreen()
        super().mouseDoubleClickEvent(event)
        
    def wheelEvent(self, event):
        if event.angleDelta().y() > 0:
            self.zoom_in()
        else:
            self.zoom_out()
        super().wheelEvent(event)
        
    def resizeEvent(self, event):
        if self.fullscreen_window.isVisible():
            self.fit_to_window()
        super().resizeEvent(event)
        
    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Escape:
            self.exit_fullscreen()
        elif event.key() == Qt.Key_Left:
            self.previous_image()
        elif event.key() == Qt.Key_Right:
            self.next_image()
        elif event.key() == Qt.Key_Plus or event.key() == Qt.Key_Equal:
            self.zoom_in()
        elif event.key() == Qt.Key_Minus:
            self.zoom_out()
        elif event.key() == Qt.Key_F:
            self.fit_to_window()
        super().keyPressEvent(event)
