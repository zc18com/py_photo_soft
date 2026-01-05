import os
from pathlib import Path
from PIL import Image
from datetime import datetime

SUPPORTED_FORMATS = {'.jpg', '.jpeg', '.png', '.bmp', '.gif', '.webp', '.tiff', '.tif'}

def get_image_files(directory):
    if not directory or not os.path.exists(directory):
        return []
    
    image_files = []
    try:
        for file in Path(directory).iterdir():
            if file.is_file() and file.suffix.lower() in SUPPORTED_FORMATS:
                image_files.append(str(file))
    except Exception as e:
        print(f'读取目录失败: {e}')
    
    return sorted(image_files)

def get_image_info(image_path):
    try:
        with Image.open(image_path) as img:
            stat = os.stat(image_path)
            size = os.path.getsize(image_path)
            created_time = datetime.fromtimestamp(stat.st_ctime)
            modified_time = datetime.fromtimestamp(stat.st_mtime)
            
            return {
                'filename': os.path.basename(image_path),
                'path': image_path,
                'width': img.width,
                'height': img.height,
                'format': img.format,
                'mode': img.mode,
                'size_bytes': size,
                'size_mb': round(size / (1024 * 1024), 2),
                'created_time': created_time,
                'modified_time': modified_time
            }
    except Exception as e:
        print(f'获取图片信息失败: {e}')
        return None

def create_thumbnail(image_path, size=(150, 150)):
    try:
        with Image.open(image_path) as img:
            img.thumbnail(size, Image.Resampling.LANCZOS)
            return img
    except Exception as e:
        print(f'创建缩略图失败: {e}')
        return None

def format_size(size_bytes):
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024.0:
            return f'{size_bytes:.2f} {unit}'
        size_bytes /= 1024.0
    return f'{size_bytes:.2f} TB'

def format_datetime(dt):
    return dt.strftime('%Y-%m-%d %H:%M:%S')

def is_image_file(file_path):
    return Path(file_path).suffix.lower() in SUPPORTED_FORMATS

def get_unique_filename(directory, filename):
    base, ext = os.path.splitext(filename)
    counter = 1
    new_filename = filename
    
    while os.path.exists(os.path.join(directory, new_filename)):
        new_filename = f'{base}_{counter}{ext}'
        counter += 1
    
    return new_filename
