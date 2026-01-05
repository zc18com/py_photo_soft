import sys
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import Qt, QTranslator, QLocale, QCoreApplication
from src.config import Config
from src.main_window import MainWindow
from src.theme_manager import ThemeManager

class PhotoBrowserApp:
    def __init__(self):
        QCoreApplication.setAttribute(Qt.AA_EnableHighDpiScaling)
        QCoreApplication.setAttribute(Qt.AA_UseHighDpiPixmaps)
        self.app = QApplication(sys.argv)
        self.config = Config()
        self.theme_manager = ThemeManager()
        self.setup_application()
        self.main_window = MainWindow(self)
        
    def setup_application(self):
        self.app.setApplicationName('Photo Browser')
        self.app.setApplicationVersion('1.0.0')
        self.app.setOrganizationName('PhotoBrowser')
        
        self.apply_theme()
        
    def apply_theme(self):
        self.theme_manager.apply_theme()
        
    def run(self):
        self.main_window.show()
        return self.app.exec_()
        
    def get_config(self):
        return self.config
        
    def get_main_window(self):
        return self.main_window
        
    def get_theme_manager(self):
        return self.theme_manager

def main():
    app = PhotoBrowserApp()
    sys.exit(app.run())

if __name__ == '__main__':
    main()
