import os
import platform
from PIL import Image

class WallpaperManager:
    def __init__(self):
        self.system = platform.system()
        
    def set_wallpaper(self, image_path, mode='fill'):
        try:
            if self.system == 'Windows':
                return self._set_wallpaper_windows(image_path, mode)
            elif self.system == 'Darwin':
                return self._set_wallpaper_macos(image_path, mode)
            elif self.system == 'Linux':
                return self._set_wallpaper_linux(image_path, mode)
            else:
                print(f'不支持的操作系统: {self.system}')
                return False
        except Exception as e:
            print(f'设置壁纸失败: {e}')
            return False
            
    def _set_wallpaper_windows(self, image_path, mode):
        import ctypes
        import win32con
        import win32api
        
        SPI_SETDESKWALLPAPER = 20
        SPIF_UPDATEINIFILE = 0x01
        SPIF_SENDWININICHANGE = 0x02
        
        abs_path = os.path.abspath(image_path)
        
        if not abs_path.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp')):
            try:
                with Image.open(abs_path) as img:
                    temp_path = os.path.join(
                        os.path.dirname(abs_path),
                        'wallpaper_temp.jpg'
                    )
                    img.convert('RGB').save(temp_path, 'JPEG', quality=95)
                    abs_path = temp_path
            except Exception as e:
                print(f'转换图片格式失败: {e}')
                return False
                
        ctypes.windll.user32.SystemParametersInfoW(
            SPI_SETDESKWALLPAPER,
            0,
            abs_path,
            SPIF_UPDATEINIFILE | SPIF_SENDWININICHANGE
        )
        
        return True
        
    def _set_wallpaper_macos(self, image_path, mode):
        import subprocess
        
        abs_path = os.path.abspath(image_path)
        
        script = f'''
        tell application "System Events"
            tell every desktop
                set picture to "{abs_path}"
            end tell
        end tell
        '''
        
        try:
            subprocess.run(['osascript', '-e', script], check=True)
            return True
        except Exception as e:
            print(f'设置macOS壁纸失败: {e}')
            return False
            
    def _set_wallpaper_linux(self, image_path, mode):
        import subprocess
        
        abs_path = os.path.abspath(image_path)
        
        desktop_env = os.environ.get('XDG_CURRENT_DESKTOP', '').lower()
        
        if 'gnome' in desktop_env or 'ubuntu' in desktop_env:
            try:
                subprocess.run([
                    'gsettings',
                    'set',
                    'org.gnome.desktop.background',
                    'picture-uri',
                    f'file://{abs_path}'
                ], check=True)
                return True
            except Exception as e:
                print(f'设置GNOME壁纸失败: {e}')
                
        elif 'kde' in desktop_env:
            try:
                subprocess.run([
                    'dbus-send',
                    '--session',
                    '--dest=org.kde.plasmashell',
                    '--type=method_call',
                    '/PlasmaShell/org/kde/PlasmaShell',
                    'org.kde.PlasmaShell.evaluateScript',
                    f'string:var Desktops = desktops();for (i=0;i<Desktops.length;i++) {{d = Desktops[i];d.wallpaperPlugin = "org.kde.image";d.currentConfigGroup = Array("Wallpaper", "org.kde.image", "General");d.writeConfig("Image", "file://{abs_path}")}}'
                ], check=True)
                return True
            except Exception as e:
                print(f'设置KDE壁纸失败: {e}')
                
        elif 'xfce' in desktop_env:
            try:
                properties = subprocess.run([
                    'xfconf-query',
                    '-c',
                    'xfce4-desktop',
                    '-p',
                    '/backdrop/screen0/monitor0/workspace0/last-image'
                ], capture_output=True, text=True, check=True)
                
                subprocess.run([
                    'xfconf-query',
                    '-c',
                    'xfce4-desktop',
                    '-p',
                    '/backdrop/screen0/monitor0/workspace0/last-image',
                    '-s',
                    abs_path
                ], check=True)
                return True
            except Exception as e:
                print(f'设置XFCE壁纸失败: {e}')
                
        print(f'不支持的桌面环境: {desktop_env}')
        return False
        
    def get_current_wallpaper(self):
        try:
            if self.system == 'Windows':
                import ctypes
                import win32con
                SPI_GETDESKWALLPAPER = 115
                MAX_PATH = 260
                buffer = ctypes.create_unicode_buffer(MAX_PATH)
                ctypes.windll.user32.SystemParametersInfoW(
                    SPI_GETDESKWALLPAPER,
                    MAX_PATH,
                    buffer,
                    0
                )
                return buffer.value
            elif self.system == 'Darwin':
                import subprocess
                script = '''
                tell application "System Events"
                    tell every desktop
                        get picture
                    end tell
                end tell
                '''
                result = subprocess.run(['osascript', '-e', script], 
                                       capture_output=True, text=True)
                return result.stdout.strip()
            elif self.system == 'Linux':
                import subprocess
                desktop_env = os.environ.get('XDG_CURRENT_DESKTOP', '').lower()
                
                if 'gnome' in desktop_env or 'ubuntu' in desktop_env:
                    result = subprocess.run([
                        'gsettings',
                        'get',
                        'org.gnome.desktop.background',
                        'picture-uri'
                    ], capture_output=True, text=True)
                    return result.stdout.strip().replace("file://", "").strip("'")
                    
        except Exception as e:
            print(f'获取当前壁纸失败: {e}')
            return None
