from PyQt5.QtWidgets import QApplication, QStyleFactory
from PyQt5.QtCore import QSettings
import os

class ThemeManager:
    LIGHT_THEME = 'light'
    DARK_THEME = 'dark'
    
    def __init__(self):
        self.settings = QSettings('PhotoBrowser', 'ThemeSettings')
        self.current_theme = self.settings.value('current_theme', self.LIGHT_THEME)
        
    def get_current_theme(self):
        return self.current_theme
    
    def set_theme(self, theme):
        if theme in [self.LIGHT_THEME, self.DARK_THEME]:
            self.current_theme = theme
            self.settings.setValue('current_theme', theme)
            self.apply_theme()
    
    def apply_theme(self):
        app = QApplication.instance()
        if not app:
            return
            
        if self.current_theme == self.DARK_THEME:
            app.setStyle(QStyleFactory.create('Fusion'))
            app.setStyleSheet(self.get_dark_stylesheet())
        else:
            app.setStyle(QStyleFactory.create('WindowsVista'))
            app.setStyleSheet(self.get_light_stylesheet())
    
    def get_light_stylesheet(self):
        return """
        QMainWindow {
            background-color: #f5f5f5;
        }
        
        QWidget {
            background-color: #ffffff;
            color: #000000;
            font-family: 'Segoe UI', Arial, sans-serif;
            font-size: 9pt;
        }
        
        QMenuBar {
            background-color: #f0f0f0;
            border-bottom: 1px solid #d0d0d0;
        }
        
        QMenuBar::item {
            padding: 5px 10px;
            background-color: transparent;
        }
        
        QMenuBar::item:selected {
            background-color: #0078d4;
            color: #ffffff;
        }
        
        QMenu {
            background-color: #ffffff;
            border: 1px solid #d0d0d0;
        }
        
        QMenu::item {
            padding: 5px 30px 5px 20px;
        }
        
        QMenu::item:selected {
            background-color: #0078d4;
            color: #ffffff;
        }
        
        QToolBar {
            background-color: #f0f0f0;
            border: none;
            spacing: 3px;
        }
        
        QToolBar::separator {
            background-color: #d0d0d0;
            width: 1px;
            margin: 3px;
        }
        
        QToolButton {
            background-color: transparent;
            border: none;
            padding: 5px;
            border-radius: 3px;
        }
        
        QToolButton:hover {
            background-color: #e5e5e5;
        }
        
        QToolButton:pressed {
            background-color: #d0d0d0;
        }
        
        QStatusBar {
            background-color: #f0f0f0;
            border-top: 1px solid #d0d0d0;
        }
        
        QListWidget {
            background-color: #ffffff;
            border: 1px solid #d0d0d0;
            alternate-background-color: #f9f9f9;
        }
        
        QListWidget::item {
            padding: 5px;
            border: none;
        }
        
        QListWidget::item:selected {
            background-color: #0078d4;
            color: #ffffff;
        }
        
        QListWidget::item:hover {
            background-color: #e5f3ff;
        }
        
        QScrollArea {
            background-color: #ffffff;
            border: 1px solid #d0d0d0;
        }
        
        QScrollBar:vertical {
            background-color: #f0f0f0;
            width: 12px;
            border-radius: 6px;
        }
        
        QScrollBar::handle:vertical {
            background-color: #c0c0c0;
            border-radius: 6px;
            min-height: 20px;
        }
        
        QScrollBar::handle:vertical:hover {
            background-color: #a0a0a0;
        }
        
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
            height: 0px;
        }
        
        QScrollBar:horizontal {
            background-color: #f0f0f0;
            height: 12px;
            border-radius: 6px;
        }
        
        QScrollBar::handle:horizontal {
            background-color: #c0c0c0;
            border-radius: 6px;
            min-width: 20px;
        }
        
        QScrollBar::handle:horizontal:hover {
            background-color: #a0a0a0;
        }
        
        QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
            width: 0px;
        }
        
        QPushButton {
            background-color: #0078d4;
            color: #ffffff;
            border: none;
            padding: 6px 12px;
            border-radius: 3px;
            font-weight: bold;
        }
        
        QPushButton:hover {
            background-color: #106ebe;
        }
        
        QPushButton:pressed {
            background-color: #005a9e;
        }
        
        QPushButton:disabled {
            background-color: #cccccc;
            color: #666666;
        }
        
        QLabel {
            color: #000000;
        }
        
        QLineEdit, QTextEdit, QPlainTextEdit {
            background-color: #ffffff;
            border: 1px solid #d0d0d0;
            padding: 3px;
            border-radius: 3px;
        }
        
        QLineEdit:focus, QTextEdit:focus, QPlainTextEdit:focus {
            border: 2px solid #0078d4;
        }
        
        QComboBox {
            background-color: #ffffff;
            border: 1px solid #d0d0d0;
            padding: 3px 15px 3px 3px;
            border-radius: 3px;
        }
        
        QComboBox:hover {
            border: 1px solid #0078d4;
        }
        
        QComboBox::drop-down {
            border: none;
            width: 20px;
        }
        
        QComboBox::down-arrow {
            image: url(none);
            border-left: 4px solid transparent;
            border-right: 4px solid transparent;
            border-top: 4px solid #000000;
        }
        
        QTabWidget::pane {
            border: 1px solid #d0d0d0;
            background-color: #ffffff;
        }
        
        QTabBar::tab {
            background-color: #f0f0f0;
            color: #000000;
            padding: 6px 12px;
            border-top-left-radius: 3px;
            border-top-right-radius: 3px;
            margin-right: 2px;
        }
        
        QTabBar::tab:selected {
            background-color: #ffffff;
            border-bottom: 2px solid #0078d4;
        }
        
        QTabBar::tab:hover {
            background-color: #e5e5e5;
        }
        
        QSlider::groove:horizontal {
            height: 6px;
            background-color: #e0e0e0;
            border-radius: 3px;
        }
        
        QSlider::handle:horizontal {
            background-color: #0078d4;
            width: 16px;
            height: 16px;
            border-radius: 8px;
            margin: -5px 0;
        }
        
        QSlider::handle:horizontal:hover {
            background-color: #106ebe;
        }
        
        QProgressBar {
            background-color: #e0e0e0;
            border: none;
            border-radius: 3px;
            text-align: center;
        }
        
        QProgressBar::chunk {
            background-color: #0078d4;
            border-radius: 3px;
        }
        
        QDockWidget {
            background-color: #f5f5f5;
            border: 1px solid #d0d0d0;
            titlebar-close-icon: url(none);
            titlebar-normal-icon: url(none);
        }
        
        QDockWidget::title {
            background-color: #f0f0f0;
            padding: 5px;
            border-bottom: 1px solid #d0d0d0;
        }
        
        QGroupBox {
            border: 1px solid #d0d0d0;
            border-radius: 3px;
            margin-top: 10px;
            padding-top: 10px;
            font-weight: bold;
        }
        
        QGroupBox::title {
            subcontrol-origin: margin;
            left: 10px;
            padding: 0 5px;
        }
        
        QCheckBox {
            spacing: 5px;
        }
        
        QCheckBox::indicator {
            width: 16px;
            height: 16px;
            border: 1px solid #d0d0d0;
            border-radius: 3px;
            background-color: #ffffff;
        }
        
        QCheckBox::indicator:checked {
            background-color: #0078d4;
            border: 1px solid #0078d4;
        }
        
        QRadioButton::indicator {
            width: 16px;
            height: 16px;
            border: 1px solid #d0d0d0;
            border-radius: 8px;
            background-color: #ffffff;
        }
        
        QRadioButton::indicator:checked {
            background-color: #0078d4;
            border: 1px solid #0078d4;
        }
        """
    
    def get_dark_stylesheet(self):
        return """
        QMainWindow {
            background-color: #1e1e1e;
        }
        
        QWidget {
            background-color: #2d2d2d;
            color: #ffffff;
            font-family: 'Segoe UI', Arial, sans-serif;
            font-size: 9pt;
        }
        
        QMenuBar {
            background-color: #2d2d2d;
            border-bottom: 1px solid #3d3d3d;
        }
        
        QMenuBar::item {
            padding: 5px 10px;
            background-color: transparent;
        }
        
        QMenuBar::item:selected {
            background-color: #0078d4;
            color: #ffffff;
        }
        
        QMenu {
            background-color: #2d2d2d;
            border: 1px solid #3d3d3d;
        }
        
        QMenu::item {
            padding: 5px 30px 5px 20px;
        }
        
        QMenu::item:selected {
            background-color: #0078d4;
            color: #ffffff;
        }
        
        QToolBar {
            background-color: #2d2d2d;
            border: none;
            spacing: 3px;
        }
        
        QToolBar::separator {
            background-color: #3d3d3d;
            width: 1px;
            margin: 3px;
        }
        
        QToolButton {
            background-color: transparent;
            border: none;
            padding: 5px;
            border-radius: 3px;
        }
        
        QToolButton:hover {
            background-color: #3d3d3d;
        }
        
        QToolButton:pressed {
            background-color: #4d4d4d;
        }
        
        QStatusBar {
            background-color: #2d2d2d;
            border-top: 1px solid #3d3d3d;
        }
        
        QListWidget {
            background-color: #1e1e1e;
            border: 1px solid #3d3d3d;
            alternate-background-color: #252525;
        }
        
        QListWidget::item {
            padding: 5px;
            border: none;
        }
        
        QListWidget::item:selected {
            background-color: #0078d4;
            color: #ffffff;
        }
        
        QListWidget::item:hover {
            background-color: #3d3d3d;
        }
        
        QScrollArea {
            background-color: #1e1e1e;
            border: 1px solid #3d3d3d;
        }
        
        QScrollBar:vertical {
            background-color: #2d2d2d;
            width: 12px;
            border-radius: 6px;
        }
        
        QScrollBar::handle:vertical {
            background-color: #5d5d5d;
            border-radius: 6px;
            min-height: 20px;
        }
        
        QScrollBar::handle:vertical:hover {
            background-color: #7d7d7d;
        }
        
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
            height: 0px;
        }
        
        QScrollBar:horizontal {
            background-color: #2d2d2d;
            height: 12px;
            border-radius: 6px;
        }
        
        QScrollBar::handle:horizontal {
            background-color: #5d5d5d;
            border-radius: 6px;
            min-width: 20px;
        }
        
        QScrollBar::handle:horizontal:hover {
            background-color: #7d7d7d;
        }
        
        QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
            width: 0px;
        }
        
        QPushButton {
            background-color: #0078d4;
            color: #ffffff;
            border: none;
            padding: 6px 12px;
            border-radius: 3px;
            font-weight: bold;
        }
        
        QPushButton:hover {
            background-color: #1084d8;
        }
        
        QPushButton:pressed {
            background-color: #0064b8;
        }
        
        QPushButton:disabled {
            background-color: #4d4d4d;
            color: #8d8d8d;
        }
        
        QLabel {
            color: #ffffff;
        }
        
        QLineEdit, QTextEdit, QPlainTextEdit {
            background-color: #1e1e1e;
            border: 1px solid #3d3d3d;
            padding: 3px;
            border-radius: 3px;
            color: #ffffff;
        }
        
        QLineEdit:focus, QTextEdit:focus, QPlainTextEdit:focus {
            border: 2px solid #0078d4;
        }
        
        QComboBox {
            background-color: #1e1e1e;
            border: 1px solid #3d3d3d;
            padding: 3px 15px 3px 3px;
            border-radius: 3px;
            color: #ffffff;
        }
        
        QComboBox:hover {
            border: 1px solid #0078d4;
        }
        
        QComboBox::drop-down {
            border: none;
            width: 20px;
        }
        
        QComboBox::down-arrow {
            image: url(none);
            border-left: 4px solid transparent;
            border-right: 4px solid transparent;
            border-top: 4px solid #ffffff;
        }
        
        QComboBox QAbstractItemView {
            background-color: #2d2d2d;
            border: 1px solid #3d3d3d;
            selection-background-color: #0078d4;
            selection-color: #ffffff;
        }
        
        QTabWidget::pane {
            border: 1px solid #3d3d3d;
            background-color: #2d2d2d;
        }
        
        QTabBar::tab {
            background-color: #2d2d2d;
            color: #ffffff;
            padding: 6px 12px;
            border-top-left-radius: 3px;
            border-top-right-radius: 3px;
            margin-right: 2px;
        }
        
        QTabBar::tab:selected {
            background-color: #3d3d3d;
            border-bottom: 2px solid #0078d4;
        }
        
        QTabBar::tab:hover {
            background-color: #3d3d3d;
        }
        
        QSlider::groove:horizontal {
            height: 6px;
            background-color: #3d3d3d;
            border-radius: 3px;
        }
        
        QSlider::handle:horizontal {
            background-color: #0078d4;
            width: 16px;
            height: 16px;
            border-radius: 8px;
            margin: -5px 0;
        }
        
        QSlider::handle:horizontal:hover {
            background-color: #1084d8;
        }
        
        QProgressBar {
            background-color: #3d3d3d;
            border: none;
            border-radius: 3px;
            text-align: center;
        }
        
        QProgressBar::chunk {
            background-color: #0078d4;
            border-radius: 3px;
        }
        
        QDockWidget {
            background-color: #2d2d2d;
            border: 1px solid #3d3d3d;
            titlebar-close-icon: url(none);
            titlebar-normal-icon: url(none);
        }
        
        QDockWidget::title {
            background-color: #2d2d2d;
            padding: 5px;
            border-bottom: 1px solid #3d3d3d;
        }
        
        QGroupBox {
            border: 1px solid #3d3d3d;
            border-radius: 3px;
            margin-top: 10px;
            padding-top: 10px;
            font-weight: bold;
        }
        
        QGroupBox::title {
            subcontrol-origin: margin;
            left: 10px;
            padding: 0 5px;
        }
        
        QCheckBox {
            spacing: 5px;
        }
        
        QCheckBox::indicator {
            width: 16px;
            height: 16px;
            border: 1px solid #3d3d3d;
            border-radius: 3px;
            background-color: #1e1e1e;
        }
        
        QCheckBox::indicator:checked {
            background-color: #0078d4;
            border: 1px solid #0078d4;
        }
        
        QRadioButton::indicator {
            width: 16px;
            height: 16px;
            border: 1px solid #3d3d3d;
            border-radius: 8px;
            background-color: #1e1e1e;
        }
        
        QRadioButton::indicator:checked {
            background-color: #0078d4;
            border: 1px solid #0078d4;
        }
        
        QDialog {
            background-color: #2d2d2d;
        }
        
        QMessageBox {
            background-color: #2d2d2d;
        }
        
        QMessageBox QLabel {
            color: #ffffff;
        }
        
        QMessageBox QPushButton {
            background-color: #0078d4;
            color: #ffffff;
            border: none;
            padding: 6px 12px;
            border-radius: 3px;
            min-width: 80px;
        }
        
        QMessageBox QPushButton:hover {
            background-color: #1084d8;
        }
        """
