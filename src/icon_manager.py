import os
from PyQt5.QtGui import QIcon, QPixmap, QPainter, QColor, QPolygon, QPen
from PyQt5.QtCore import Qt, QSize, QPoint

class IconManager:
    def __init__(self):
        self.icon_cache = {}
        self.current_theme = 'light'
        
    def set_theme(self, theme):
        self.current_theme = theme
        self.icon_cache.clear()
        
    def get_icon(self, name, size=None):
        cache_key = f"{name}_{self.current_theme}_{size}"
        if cache_key in self.icon_cache:
            return self.icon_cache[cache_key]
        
        icon = self._create_icon(name, size)
        self.icon_cache[cache_key] = icon
        return icon
    
    def _create_icon(self, name, size=None):
        if size is None:
            size = QSize(24, 24)
        
        pixmap = QPixmap(size)
        pixmap.fill(Qt.transparent)
        
        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.Antialiasing)
        
        if self.current_theme == 'dark':
            color = QColor(255, 255, 255)
        else:
            color = QColor(0, 0, 0)
        
        pen = QPen(color, 2)
        painter.setPen(pen)
        painter.setBrush(color)
        
        self._draw_icon(painter, name, size)
        
        painter.end()
        
        return QIcon(pixmap)
    
    def _draw_icon(self, painter, name, size):
        w, h = size.width(), size.height()
        margin = w * 0.2
        draw_w = w - 2 * margin
        draw_h = h - 2 * margin
        
        if name == 'open_folder':
            painter.drawRect(int(margin), int(margin + draw_h * 0.3), int(draw_w), int(draw_h * 0.7))
            painter.drawRect(int(margin), int(margin), int(draw_w * 0.6), int(draw_h * 0.3))
        
        elif name == 'previous':
            points = QPolygon([
                QPoint(int(margin + draw_w * 0.7), int(margin)),
                QPoint(int(margin + draw_w * 0.7), int(margin + draw_h)),
                QPoint(int(margin), int(margin + draw_h * 0.5))
            ])
            painter.drawPolygon(points)
        
        elif name == 'next':
            points = QPolygon([
                QPoint(int(margin + draw_w * 0.3), int(margin)),
                QPoint(int(margin + draw_w * 0.3), int(margin + draw_h)),
                QPoint(int(margin + draw_w), int(margin + draw_h * 0.5))
            ])
            painter.drawPolygon(points)
        
        elif name == 'zoom_in':
            painter.drawRect(int(margin), int(margin), int(draw_w), int(draw_h))
            painter.drawLine(int(margin + draw_w * 0.5), int(margin), int(margin + draw_w * 0.5), int(margin + draw_h))
            painter.drawLine(int(margin), int(margin + draw_h * 0.5), int(margin + draw_w), int(margin + draw_h * 0.5))
        
        elif name == 'zoom_out':
            painter.drawRect(int(margin), int(margin), int(draw_w), int(draw_h))
            painter.drawLine(int(margin + draw_w * 0.5), int(margin), int(margin + draw_w * 0.5), int(margin + draw_h))
        
        elif name == 'fit':
            painter.drawRect(int(margin), int(margin), int(draw_w), int(draw_h))
            painter.drawRect(int(margin + draw_w * 0.2), int(margin + draw_h * 0.2), int(draw_w * 0.6), int(draw_h * 0.6))
        
        elif name == 'fullscreen':
            painter.drawRect(int(margin), int(margin), int(draw_w), int(draw_h))
            painter.drawRect(int(margin + draw_w * 0.1), int(margin + draw_h * 0.1), int(draw_w * 0.8), int(draw_h * 0.8))
        
        elif name == 'edit':
            painter.drawRect(int(margin + draw_w * 0.3), int(margin), int(draw_w * 0.7), int(draw_h * 0.7))
            painter.drawRect(int(margin), int(margin + draw_h * 0.3), int(draw_w * 0.7), int(draw_h * 0.7))
        
        elif name == 'rotate_left':
            painter.drawEllipse(int(margin), int(margin), int(draw_w), int(draw_h))
            painter.drawLine(int(margin + draw_w * 0.5), int(margin + draw_h * 0.5), int(margin), int(margin + draw_h * 0.5))
            painter.drawLine(int(margin + draw_w * 0.5), int(margin + draw_h * 0.5), int(margin + draw_w * 0.5), int(margin + draw_h))
        
        elif name == 'rotate_right':
            painter.drawEllipse(int(margin), int(margin), int(draw_w), int(draw_h))
            painter.drawLine(int(margin + draw_w * 0.5), int(margin + draw_h * 0.5), int(margin + draw_w), int(margin + draw_h * 0.5))
            painter.drawLine(int(margin + draw_w * 0.5), int(margin + draw_h * 0.5), int(margin + draw_w * 0.5), int(margin))
        
        elif name == 'slideshow':
            painter.drawRect(int(margin), int(margin), int(draw_w * 0.7), int(draw_h))
            points = QPolygon([
                QPoint(int(margin + draw_w * 0.8), int(margin + draw_h * 0.3)),
                QPoint(int(margin + draw_w * 0.8), int(margin + draw_h * 0.7)),
                QPoint(int(margin + draw_w), int(margin + draw_h * 0.5))
            ])
            painter.drawPolygon(points)
        
        elif name == 'wallpaper':
            painter.drawRect(int(margin), int(margin), int(draw_w), int(draw_h))
            painter.drawLine(int(margin), int(margin), int(margin + draw_w * 0.5), int(margin + draw_h * 0.5))
            painter.drawLine(int(margin + draw_w * 0.5), int(margin + draw_h * 0.5), int(margin + draw_w), int(margin))
            painter.drawLine(int(margin + draw_w), int(margin), int(margin + draw_w), int(margin + draw_h))
            painter.drawLine(int(margin + draw_w), int(margin + draw_h), int(margin), int(margin + draw_h))
            painter.drawLine(int(margin), int(margin + draw_h), int(margin), int(margin))
        
        elif name == 'batch':
            painter.drawRect(int(margin), int(margin), int(draw_w * 0.4), int(draw_h * 0.4))
            painter.drawRect(int(margin + draw_w * 0.6), int(margin + draw_h * 0.6), int(draw_w * 0.4), int(draw_h * 0.4))
            painter.drawRect(int(margin + draw_w * 0.3), int(margin + draw_h * 0.3), int(draw_w * 0.4), int(draw_h * 0.4))
        
        elif name == 'theme_light':
            painter.drawEllipse(int(margin), int(margin), int(draw_w), int(draw_h))
            painter.drawLine(int(margin + draw_w * 0.5), int(margin), int(margin + draw_w * 0.5), int(margin + draw_h))
            painter.drawLine(int(margin), int(margin + draw_h * 0.5), int(margin + draw_w), int(margin + draw_h * 0.5))
        
        elif name == 'theme_dark':
            painter.drawEllipse(int(margin), int(margin), int(draw_w), int(draw_h))
            painter.drawEllipse(int(margin + draw_w * 0.2), int(margin + draw_h * 0.2), int(draw_w * 0.6), int(draw_h * 0.6))
        
        elif name == 'grid_view':
            cell_w = draw_w / 3
            cell_h = draw_h / 3
            for i in range(3):
                for j in range(3):
                    painter.drawRect(int(margin + i * cell_w), int(margin + j * cell_h), int(cell_w), int(cell_h))
        
        elif name == 'list_view':
            item_h = draw_h / 4
            for i in range(4):
                painter.drawRect(int(margin), int(margin + i * item_h), int(draw_w), int(item_h))
        
        elif name == 'delete':
            painter.drawRect(int(margin), int(margin), int(draw_w), int(draw_h))
            painter.drawLine(int(margin), int(margin), int(margin + draw_w), int(margin + draw_h))
            painter.drawLine(int(margin + draw_w), int(margin), int(margin), int(margin + draw_h))
        
        elif name == 'about':
            painter.drawEllipse(int(margin), int(margin), int(draw_w), int(draw_h))
            painter.drawText(int(margin), int(margin + draw_h), '?')
