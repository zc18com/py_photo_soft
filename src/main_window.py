import os
from PyQt5.QtWidgets import (QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, 
                             QSplitter, QMenuBar, QToolBar, QStatusBar, QAction,
                             QFileDialog, QMessageBox, QDockWidget, QLabel)
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QIcon, QPixmap
from src.thumbnail_view import ThumbnailView
from src.image_viewer import ImageViewer
from src.utils import get_image_files, get_image_info
from src.icon_manager import IconManager

class MainWindow(QMainWindow):
    def __init__(self, app):
        super().__init__()
        self.app = app
        self.config = app.get_config()
        self.icon_manager = IconManager()
        self.current_folder = None
        self.image_files = []
        self.current_image_index = -1
        
        self.init_ui()
        self.load_settings()
        
    def init_ui(self):
        self.setWindowTitle('Photo Browser')
        self.setMinimumSize(800, 600)
        
        self.create_menu_bar()
        self.create_tool_bar()
        self.create_central_widget()
        self.create_status_bar()
        
        self.setup_shortcuts()
        
    def create_menu_bar(self):
        menubar = self.menuBar()
        
        file_menu = menubar.addMenu('文件(&F)')
        
        open_folder_action = QAction('打开文件夹(&O)', self)
        open_folder_action.setShortcut('Ctrl+O')
        open_folder_action.triggered.connect(self.open_folder)
        file_menu.addAction(open_folder_action)
        
        file_menu.addSeparator()
        
        exit_action = QAction('退出(&X)', self)
        exit_action.setShortcut('Ctrl+Q')
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        edit_menu = menubar.addMenu('编辑(&E)')
        
        rotate_left_action = QAction('向左旋转(&L)', self)
        rotate_left_action.setShortcut('Ctrl+L')
        rotate_left_action.triggered.connect(self.rotate_left)
        edit_menu.addAction(rotate_left_action)
        
        rotate_right_action = QAction('向右旋转(&R)', self)
        rotate_right_action.setShortcut('Ctrl+R')
        rotate_right_action.triggered.connect(self.rotate_right)
        edit_menu.addAction(rotate_right_action)
        
        edit_menu.addSeparator()
        
        edit_image_action = QAction('编辑图片(&E)', self)
        edit_image_action.setShortcut('Ctrl+E')
        edit_image_action.triggered.connect(self.open_editor)
        edit_menu.addAction(edit_image_action)
        
        view_menu = menubar.addMenu('查看(&V)')
        
        fullscreen_action = QAction('全屏(&F)', self)
        fullscreen_action.setShortcut('F11')
        fullscreen_action.triggered.connect(self.toggle_fullscreen)
        view_menu.addAction(fullscreen_action)
        
        view_menu.addSeparator()
        
        grid_view_action = QAction('网格视图(&G)', self)
        grid_view_action.triggered.connect(lambda: self.set_view_mode('grid'))
        view_menu.addAction(grid_view_action)
        
        list_view_action = QAction('列表视图(&L)', self)
        list_view_action.triggered.connect(lambda: self.set_view_mode('list'))
        view_menu.addAction(list_view_action)
        
        tools_menu = menubar.addMenu('工具(&T)')
        
        slideshow_action = QAction('幻灯片播放(&S)', self)
        slideshow_action.setShortcut('F5')
        slideshow_action.triggered.connect(self.start_slideshow)
        tools_menu.addAction(slideshow_action)
        
        set_wallpaper_action = QAction('设为壁纸(&W)', self)
        set_wallpaper_action.triggered.connect(self.set_wallpaper)
        tools_menu.addAction(set_wallpaper_action)
        
        tools_menu.addSeparator()
        
        batch_action = QAction('批量操作(&B)', self)
        batch_action.triggered.connect(self.open_batch_operations)
        tools_menu.addAction(batch_action)
        
        tools_menu.addSeparator()
        
        theme_menu = tools_menu.addMenu('主题(&T)')
        
        light_theme_action = QAction('浅色主题(&L)', self)
        light_theme_action.triggered.connect(lambda: self.set_theme('light'))
        theme_menu.addAction(light_theme_action)
        
        dark_theme_action = QAction('深色主题(&D)', self)
        dark_theme_action.triggered.connect(lambda: self.set_theme('dark'))
        theme_menu.addAction(dark_theme_action)
        
        help_menu = menubar.addMenu('帮助(&H)')
        
        about_action = QAction('关于(&A)', self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)
        
    def create_tool_bar(self):
        toolbar = QToolBar('主工具栏')
        toolbar.setMovable(False)
        toolbar.setIconSize(QSize(24, 24))
        self.addToolBar(toolbar)
        
        open_folder_action = QAction('打开文件夹', self)
        open_folder_action.setIcon(self.icon_manager.get_icon('open_folder'))
        open_folder_action.triggered.connect(self.open_folder)
        toolbar.addAction(open_folder_action)
        
        toolbar.addSeparator()
        
        prev_action = QAction('上一张', self)
        prev_action.setShortcut('Left')
        prev_action.setIcon(self.icon_manager.get_icon('previous'))
        prev_action.triggered.connect(self.previous_image)
        toolbar.addAction(prev_action)
        
        next_action = QAction('下一张', self)
        next_action.setShortcut('Right')
        next_action.setIcon(self.icon_manager.get_icon('next'))
        next_action.triggered.connect(self.next_image)
        toolbar.addAction(next_action)
        
        toolbar.addSeparator()
        
        zoom_in_action = QAction('放大', self)
        zoom_in_action.setShortcut('+')
        zoom_in_action.setIcon(self.icon_manager.get_icon('zoom_in'))
        zoom_in_action.triggered.connect(self.zoom_in)
        toolbar.addAction(zoom_in_action)
        
        zoom_out_action = QAction('缩小', self)
        zoom_out_action.setShortcut('-')
        zoom_out_action.setIcon(self.icon_manager.get_icon('zoom_out'))
        zoom_out_action.triggered.connect(self.zoom_out)
        toolbar.addAction(zoom_out_action)
        
        fit_action = QAction('适应窗口', self)
        fit_action.setShortcut('F')
        fit_action.setIcon(self.icon_manager.get_icon('fit'))
        fit_action.triggered.connect(self.fit_to_window)
        toolbar.addAction(fit_action)
        
        toolbar.addSeparator()
        
        fullscreen_action = QAction('全屏', self)
        fullscreen_action.setShortcut('F11')
        fullscreen_action.setIcon(self.icon_manager.get_icon('fullscreen'))
        fullscreen_action.triggered.connect(self.toggle_fullscreen)
        toolbar.addAction(fullscreen_action)
        
        toolbar.addSeparator()
        
        edit_action = QAction('编辑', self)
        edit_action.setShortcut('Ctrl+E')
        edit_action.setIcon(self.icon_manager.get_icon('edit'))
        edit_action.triggered.connect(self.open_editor)
        toolbar.addAction(edit_action)
        
    def create_central_widget(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        layout = QHBoxLayout(central_widget)
        layout.setContentsMargins(0, 0, 0, 0)
        
        splitter = QSplitter(Qt.Horizontal)
        
        self.thumbnail_view = ThumbnailView(self)
        self.image_viewer = ImageViewer(self)
        
        splitter.addWidget(self.thumbnail_view)
        splitter.addWidget(self.image_viewer)
        
        splitter.setSizes([300, 900])
        
        layout.addWidget(splitter)
        
    def create_status_bar(self):
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        
        self.image_info_label = QLabel('就绪')
        self.status_bar.addPermanentWidget(self.image_info_label)
        
    def setup_shortcuts(self):
        pass
        
    def load_settings(self):
        window_size = self.config.get('window_size', {'width': 1200, 'height': 800})
        window_position = self.config.get('window_position', {'x': 100, 'y': 100})
        
        self.resize(window_size['width'], window_size['height'])
        self.move(window_position['x'], window_position['y'])
        
        view_mode = self.config.get('view_mode', 'grid')
        self.set_view_mode(view_mode)
        
    def save_settings(self):
        self.config.set('window_size', {
            'width': self.width(),
            'height': self.height()
        })
        self.config.set('window_position', {
            'x': self.x(),
            'y': self.y()
        })
        
    def open_folder(self):
        folder_path = QFileDialog.getExistingDirectory(self, '选择图片文件夹')
        if folder_path:
            self.load_folder(folder_path)
            
    def load_folder(self, folder_path):
        self.current_folder = folder_path
        self.image_files = get_image_files(folder_path)
        
        if self.image_files:
            self.config.add_recent_folder(folder_path)
            self.thumbnail_view.load_images(self.image_files)
            self.current_image_index = 0
            self.load_image(0)
            self.status_bar.showMessage(f'已加载 {len(self.image_files)} 张图片')
        else:
            QMessageBox.information(self, '提示', '所选文件夹中没有支持的图片文件')
            
    def load_image(self, index):
        if 0 <= index < len(self.image_files):
            self.current_image_index = index
            image_path = self.image_files[index]
            self.image_viewer.load_image(image_path)
            self.update_image_info(image_path)
            self.thumbnail_view.select_image(index)
            
    def update_image_info(self, image_path):
        info = get_image_info(image_path)
        if info:
            info_text = f"{info['filename']} - {info['width']}x{info['height']} - {info['size_mb']} MB"
            self.image_info_label.setText(info_text)
            
    def previous_image(self):
        if self.current_image_index > 0:
            self.load_image(self.current_image_index - 1)
            
    def next_image(self):
        if self.current_image_index < len(self.image_files) - 1:
            self.load_image(self.current_image_index + 1)
            
    def zoom_in(self):
        self.image_viewer.zoom_in()
        
    def zoom_out(self):
        self.image_viewer.zoom_out()
        
    def fit_to_window(self):
        self.image_viewer.fit_to_window()
        
    def toggle_fullscreen(self):
        self.image_viewer.toggle_fullscreen()
            
    def set_view_mode(self, mode):
        self.config.set('view_mode', mode)
        self.thumbnail_view.set_view_mode(mode)
        
    def set_theme(self, theme):
        self.app.get_theme_manager().set_theme(theme)
        self.icon_manager.set_theme(theme)
        self.refresh_icons()
        
    def refresh_icons(self):
        for action in self.findChildren(QAction):
            if action.icon():
                action_name = action.text().replace('&', '').strip()
                icon_map = {
                    '打开文件夹': 'open_folder',
                    '上一张': 'previous',
                    '下一张': 'next',
                    '放大': 'zoom_in',
                    '缩小': 'zoom_out',
                    '适应窗口': 'fit',
                    '全屏': 'fullscreen',
                    '编辑': 'edit'
                }
                if action_name in icon_map:
                    action.setIcon(self.icon_manager.get_icon(icon_map[action_name]))
        
    def rotate_left(self):
        self.image_viewer.rotate_left()
        
    def rotate_right(self):
        self.image_viewer.rotate_right()
        
    def open_editor(self):
        if self.current_image_index >= 0:
            image_path = self.image_files[self.current_image_index]
            from src.image_editor import ImageEditor
            editor = ImageEditor(image_path, self)
            editor.exec_()
            
    def start_slideshow(self):
        if self.image_files:
            self.image_viewer.start_slideshow(self.image_files, self.current_image_index)
            
    def set_wallpaper(self):
        if self.current_image_index >= 0:
            image_path = self.image_files[self.current_image_index]
            from src.wallpaper import WallpaperManager
            manager = WallpaperManager()
            mode = self.config.get('wallpaper_mode', 'fill')
            if manager.set_wallpaper(image_path, mode):
                QMessageBox.information(self, '成功', '壁纸设置成功！')
            else:
                QMessageBox.warning(self, '失败', '壁纸设置失败！')
                
    def open_batch_operations(self):
        selected_images = self.thumbnail_view.get_selected_images()
        if not selected_images:
            if self.image_files:
                selected_images = self.image_files
            else:
                QMessageBox.information(self, '提示', '没有可操作的图片')
                return
                
        from src.batch_operations import BatchOperationDialog
        dialog = BatchOperationDialog(selected_images, self)
        dialog.exec_()
        
        if self.current_folder:
            self.load_folder(self.current_folder)
                
    def show_about(self):
        QMessageBox.about(self, '关于 Photo Browser',
                        'Photo Browser v1.0.0\n\n'
                        '一个功能丰富的桌面相册浏览器应用\n'
                        '基于 Python 和 PyQt5 开发\n\n'
                        '功能特性：\n'
                        '- 图片浏览\n'
                        '- 全屏查看和幻灯片播放\n'
                        '- 壁纸设置\n'
                        '- 图片编辑\n'
                        '- 文件管理\n'
                        '- 主题切换')
        
    def closeEvent(self, event):
        self.save_settings()
        event.accept()
