import os
from PyQt5.QtWidgets import (QListWidget, QListWidgetItem, QListView, QWidget, 
                             QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QMenu, QMessageBox)
from PyQt5.QtCore import Qt, QSize, QThread, pyqtSignal, QMimeData
from PyQt5.QtGui import QPixmap, QImage, QIcon, QDrag
from src.utils import create_thumbnail, get_image_info

class ThumbnailLoader(QThread):
    thumbnail_loaded = pyqtSignal(int, QPixmap)
    
    def __init__(self, image_paths, start_index=0):
        super().__init__()
        self.image_paths = image_paths
        self.start_index = start_index
        self.running = True
        
    def run(self):
        for i, image_path in enumerate(self.image_paths):
            if not self.running:
                break
            index = self.start_index + i
            thumbnail = create_thumbnail(image_path)
            if thumbnail:
                thumbnail = thumbnail.convert('RGB')
                width, height = thumbnail.size
                data = thumbnail.tobytes('raw', 'RGB')
                qimage = QImage(data, width, height, width * 3, QImage.Format_RGB888)
                pixmap = QPixmap.fromImage(qimage)
                self.thumbnail_loaded.emit(index, pixmap)
                
    def stop(self):
        self.running = False

class ThumbnailView(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        self.image_paths = []
        self.view_mode = 'grid'
        self.thumbnail_loader = None
        
        self.init_ui()
        
    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        
        toolbar_layout = QHBoxLayout()
        
        self.grid_btn = QPushButton('网格')
        self.grid_btn.setCheckable(True)
        self.grid_btn.setChecked(True)
        self.grid_btn.clicked.connect(lambda: self.set_view_mode('grid'))
        toolbar_layout.addWidget(self.grid_btn)
        
        self.list_btn = QPushButton('列表')
        self.list_btn.setCheckable(True)
        self.list_btn.clicked.connect(lambda: self.set_view_mode('list'))
        toolbar_layout.addWidget(self.list_btn)
        
        toolbar_layout.addStretch()
        
        sort_label = QLabel('排序:')
        toolbar_layout.addWidget(sort_label)
        
        self.sort_combo = QPushButton('名称')
        self.sort_combo.clicked.connect(self.show_sort_menu)
        toolbar_layout.addWidget(self.sort_combo)
        
        layout.addLayout(toolbar_layout)
        
        self.list_widget = QListWidget()
        self.list_widget.setViewMode(QListView.IconMode)
        self.list_widget.setIconSize(QSize(150, 150))
        self.list_widget.setGridSize(QSize(170, 200))
        self.list_widget.setResizeMode(QListView.Adjust)
        self.list_widget.setSpacing(10)
        self.list_widget.setMovement(QListView.Static)
        self.list_widget.setWrapping(True)
        self.list_widget.setDragEnabled(True)
        self.list_widget.setAcceptDrops(True)
        self.list_widget.setDropIndicatorShown(True)
        self.list_widget.itemDoubleClicked.connect(self.on_item_double_clicked)
        self.list_widget.itemClicked.connect(self.on_item_clicked)
        
        layout.addWidget(self.list_widget)
        
    def set_view_mode(self, mode):
        self.view_mode = mode
        if mode == 'grid':
            self.list_widget.setViewMode(QListView.IconMode)
            self.list_widget.setIconSize(QSize(150, 150))
            self.list_widget.setGridSize(QSize(170, 200))
            self.grid_btn.setChecked(True)
            self.list_btn.setChecked(False)
        else:
            self.list_widget.setViewMode(QListView.ListMode)
            self.list_widget.setIconSize(QSize(80, 80))
            self.list_widget.setGridSize(QSize())
            self.grid_btn.setChecked(False)
            self.list_btn.setChecked(True)
            
    def load_images(self, image_paths):
        self.image_paths = image_paths
        self.list_widget.clear()
        
        if self.thumbnail_loader:
            self.thumbnail_loader.stop()
            self.thumbnail_loader.wait()
            
        for i, path in enumerate(image_paths):
            item = QListWidgetItem()
            item.setData(Qt.UserRole, path)
            item.setTextAlignment(Qt.AlignCenter)
            
            filename = os.path.basename(path)
            if self.view_mode == 'grid':
                item.setText(filename)
                item.setSizeHint(QSize(170, 200))
            else:
                item.setText(f'{filename}\n{os.path.dirname(path)}')
                item.setSizeHint(QSize(0, 100))
                
            self.list_widget.addItem(item)
            
        self.thumbnail_loader = ThumbnailLoader(image_paths)
        self.thumbnail_loader.thumbnail_loaded.connect(self.on_thumbnail_loaded)
        self.thumbnail_loader.start()
        
    def on_thumbnail_loaded(self, index, pixmap):
        if index < self.list_widget.count():
            item = self.list_widget.item(index)
            icon = QIcon(pixmap)
            item.setIcon(icon)
            
    def select_image(self, index):
        if 0 <= index < self.list_widget.count():
            self.list_widget.setCurrentRow(index)
            
    def on_item_clicked(self, item):
        image_path = item.data(Qt.UserRole)
        index = self.image_paths.index(image_path)
        self.main_window.load_image(index)
        
    def on_item_double_clicked(self, item):
        image_path = item.data(Qt.UserRole)
        index = self.image_paths.index(image_path)
        self.main_window.load_image(index)
        self.main_window.image_viewer.toggle_fullscreen()
        
    def contextMenuEvent(self, event):
        item = self.list_widget.currentItem()
        if item:
            image_path = item.data(Qt.UserRole)
            menu = QMenu(self)
            
            open_action = menu.addAction('打开')
            open_action.triggered.connect(lambda: self.main_window.load_image(
                self.image_paths.index(image_path)))
            
            menu.addSeparator()
            
            delete_action = menu.addAction('删除')
            delete_action.triggered.connect(lambda: self.delete_image(image_path))
            
            menu.addSeparator()
            
            favorite_action = menu.addAction('添加到收藏')
            favorite_action.triggered.connect(lambda: self.add_to_favorite(image_path))
            
            menu.exec_(event.globalPos())
            
    def delete_image(self, image_path):
        from PyQt5.QtWidgets import QMessageBox
        reply = QMessageBox.question(self, '确认删除',
                                    f'确定要删除 {os.path.basename(image_path)} 吗？',
                                    QMessageBox.Yes | QMessageBox.No)
        if reply == QMessageBox.Yes:
            try:
                os.remove(image_path)
                index = self.image_paths.index(image_path)
                self.list_widget.takeItem(index)
                self.image_paths.pop(index)
                if self.main_window.current_image_index >= len(self.image_paths):
                    self.main_window.current_image_index = len(self.image_paths) - 1
                if self.main_window.current_image_index >= 0:
                    self.main_window.load_image(self.main_window.current_image_index)
                self.main_window.status_bar.showMessage('图片已删除')
            except Exception as e:
                QMessageBox.warning(self, '错误', f'删除失败: {str(e)}')
                
    def add_to_favorite(self, image_path):
        self.main_window.config.add_favorite(image_path)
        self.main_window.status_bar.showMessage('已添加到收藏')
        
    def get_selected_images(self):
        selected_items = self.list_widget.selectedItems()
        selected_paths = []
        for item in selected_items:
            selected_paths.append(item.data(Qt.UserRole))
        return selected_paths
        
    def clear(self):
        self.list_widget.clear()
        self.image_paths = []
        
    def show_sort_menu(self):
        menu = QMenu(self)
        
        name_action = menu.addAction('按名称')
        name_action.triggered.connect(lambda: self.sort_images('name'))
        
        size_action = menu.addAction('按大小')
        size_action.triggered.connect(lambda: self.sort_images('size'))
        
        date_action = menu.addAction('按日期')
        date_action.triggered.connect(lambda: self.sort_images('date'))
        
        menu.exec_(self.sort_combo.mapToGlobal(self.sort_combo.rect().bottomLeft()))
        
    def sort_images(self, criteria):
        if not self.image_paths:
            return
            
        if criteria == 'name':
            self.image_paths.sort(key=lambda x: os.path.basename(x).lower())
        elif criteria == 'size':
            self.image_paths.sort(key=lambda x: os.path.getsize(x), reverse=True)
        elif criteria == 'date':
            self.image_paths.sort(key=lambda x: os.path.getmtime(x), reverse=True)
            
        self.load_images(self.image_paths)
        self.main_window.status_bar.showMessage(f'已按{criteria}排序')
        
    def dragEnterEvent(self, event):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()
        else:
            event.ignore()
            
    def dragMoveEvent(self, event):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()
        else:
            event.ignore()
            
    def dropEvent(self, event):
        if event.mimeData().hasUrls():
            urls = event.mimeData().urls()
            image_paths = []
            for url in urls:
                if url.isLocalFile():
                    path = url.toLocalFile()
                    if os.path.isfile(path) and path.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp', '.gif', '.webp')):
                        image_paths.append(path)
                    elif os.path.isdir(path):
                        from src.utils import get_image_files
                        image_paths.extend(get_image_files(path))
            
            if image_paths:
                self.image_paths.extend(image_paths)
                self.load_images(self.image_paths)
                self.main_window.status_bar.showMessage(f'已添加 {len(image_paths)} 张图片')
            
            event.acceptProposedAction()
        else:
            event.ignore()
            
    def closeEvent(self, event):
        if self.thumbnail_loader:
            self.thumbnail_loader.stop()
            self.thumbnail_loader.wait()
        event.accept()
