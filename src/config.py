import json
import os
from pathlib import Path

class Config:
    def __init__(self):
        self.config_dir = Path.home() / '.photo_browser'
        self.config_file = self.config_dir / 'config.json'
        self.config = self._load_default_config()
        self.load()

    def _load_default_config(self):
        return {
            'theme': 'light',
            'window_size': {'width': 1200, 'height': 800},
            'window_position': {'x': 100, 'y': 100},
            'thumbnail_size': 150,
            'view_mode': 'grid',
            'recent_folders': [],
            'favorite_images': [],
            'slideshow_interval': 3,
            'wallpaper_mode': 'fill',
            'editor_settings': {
                'brightness': 0,
                'contrast': 0,
                'saturation': 0
            }
        }

    def load(self):
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    loaded_config = json.load(f)
                    self.config.update(loaded_config)
            except Exception as e:
                print(f'加载配置文件失败: {e}')

    def save(self):
        self.config_dir.mkdir(parents=True, exist_ok=True)
        with open(self.config_file, 'w', encoding='utf-8') as f:
            json.dump(self.config, f, indent=2, ensure_ascii=False)

    def get(self, key, default=None):
        return self.config.get(key, default)

    def set(self, key, value):
        self.config[key] = value
        self.save()

    def add_recent_folder(self, folder_path):
        recent = self.get('recent_folders', [])
        if folder_path in recent:
            recent.remove(folder_path)
        recent.insert(0, folder_path)
        recent = recent[:10]
        self.set('recent_folders', recent)

    def add_favorite(self, image_path):
        favorites = self.get('favorite_images', [])
        if image_path not in favorites:
            favorites.append(image_path)
            self.set('favorite_images', favorites)

    def remove_favorite(self, image_path):
        favorites = self.get('favorite_images', [])
        if image_path in favorites:
            favorites.remove(image_path)
            self.set('favorite_images', favorites)

    def is_favorite(self, image_path):
        favorites = self.get('favorite_images', [])
        return image_path in favorites
