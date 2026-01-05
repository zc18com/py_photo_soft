import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.app import PhotoBrowserApp

def main():
    app = PhotoBrowserApp()
    sys.exit(app.run())

if __name__ == '__main__':
    main()
