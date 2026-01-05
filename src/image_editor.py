import os
from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QSlider, QSpinBox, QDoubleSpinBox,
                             QGroupBox, QFileDialog, QMessageBox, QTabWidget,
                             QWidget, QComboBox, QCheckBox)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap, QImage
from PIL import Image, ImageEnhance, ImageOps
import numpy as np

class ImageEditor(QDialog):
    def __init__(self, image_path, parent=None):
        super().__init__(parent)
        self.image_path = image_path
        self.original_image = None
        self.current_image = None
        self.rotation = 0
        self.flip_horizontal = False
        self.flip_vertical = False
        self.brightness = 1.0
        self.contrast = 1.0
        self.saturation = 1.0
        self.sharpness = 1.0
        
        self.load_image()
        self.init_ui()
        
    def load_image(self):
        try:
            with Image.open(self.image_path) as img:
                self.original_image = img.copy()
                self.current_image = img.copy()
        except Exception as e:
            QMessageBox.critical(self, '错误', f'加载图片失败: {str(e)}')
            self.reject()
            
    def init_ui(self):
        self.setWindowTitle('图片编辑器')
        self.setMinimumSize(900, 600)
        
        layout = QVBoxLayout(self)
        
        preview_layout = QHBoxLayout()
        
        self.original_label = QLabel('原始图片')
        self.original_label.setAlignment(Qt.AlignCenter)
        self.original_label.setMinimumSize(300, 300)
        self.original_label.setStyleSheet('border: 1px solid #ccc;')
        
        self.edited_label = QLabel('编辑后')
        self.edited_label.setAlignment(Qt.AlignCenter)
        self.edited_label.setMinimumSize(300, 300)
        self.edited_label.setStyleSheet('border: 1px solid #ccc;')
        
        preview_layout.addWidget(self.original_label)
        preview_layout.addWidget(self.edited_label)
        
        layout.addLayout(preview_layout)
        
        tabs = QTabWidget()
        
        transform_tab = self.create_transform_tab()
        adjust_tab = self.create_adjust_tab()
        resize_tab = self.create_resize_tab()
        crop_tab = self.create_crop_tab()
        
        tabs.addTab(transform_tab, '变换')
        tabs.addTab(adjust_tab, '调整')
        tabs.addTab(resize_tab, '尺寸')
        tabs.addTab(crop_tab, '裁剪')
        
        layout.addWidget(tabs)
        
        button_layout = QHBoxLayout()
        
        reset_btn = QPushButton('重置')
        reset_btn.clicked.connect(self.reset)
        button_layout.addWidget(reset_btn)
        
        button_layout.addStretch()
        
        cancel_btn = QPushButton('取消')
        cancel_btn.clicked.connect(self.reject)
        button_layout.addWidget(cancel_btn)
        
        save_btn = QPushButton('保存')
        save_btn.clicked.connect(self.save)
        button_layout.addWidget(save_btn)
        
        save_as_btn = QPushButton('另存为')
        save_as_btn.clicked.connect(self.save_as)
        button_layout.addWidget(save_as_btn)
        
        layout.addLayout(button_layout)
        
        self.update_preview()
        
    def create_transform_tab(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        rotation_group = QGroupBox('旋转')
        rotation_layout = QVBoxLayout()
        
        self.rotation_slider = QSlider(Qt.Horizontal)
        self.rotation_slider.setRange(0, 360)
        self.rotation_slider.setValue(0)
        self.rotation_slider.valueChanged.connect(self.on_rotation_changed)
        rotation_layout.addWidget(self.rotation_slider)
        
        rotation_value_layout = QHBoxLayout()
        rotation_value_layout.addWidget(QLabel('角度:'))
        self.rotation_value = QLabel('0°')
        rotation_value_layout.addWidget(self.rotation_value)
        rotation_value_layout.addStretch()
        rotation_layout.addLayout(rotation_value_layout)
        
        rotate_buttons = QHBoxLayout()
        rotate_left_btn = QPushButton('向左旋转90°')
        rotate_left_btn.clicked.connect(lambda: self.rotate(-90))
        rotate_right_btn = QPushButton('向右旋转90°')
        rotate_right_btn.clicked.connect(lambda: self.rotate(90))
        rotate_buttons.addWidget(rotate_left_btn)
        rotate_buttons.addWidget(rotate_right_btn)
        rotation_layout.addLayout(rotate_buttons)
        
        rotation_group.setLayout(rotation_layout)
        layout.addWidget(rotation_group)
        
        flip_group = QGroupBox('翻转')
        flip_layout = QHBoxLayout()
        
        self.flip_h_check = QCheckBox('水平翻转')
        self.flip_h_check.stateChanged.connect(self.on_flip_changed)
        flip_layout.addWidget(self.flip_h_check)
        
        self.flip_v_check = QCheckBox('垂直翻转')
        self.flip_v_check.stateChanged.connect(self.on_flip_changed)
        flip_layout.addWidget(self.flip_v_check)
        
        flip_group.setLayout(flip_layout)
        layout.addWidget(flip_group)
        
        layout.addStretch()
        
        return widget
        
    def create_adjust_tab(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        brightness_group = QGroupBox('亮度')
        brightness_layout = QVBoxLayout()
        
        self.brightness_slider = QSlider(Qt.Horizontal)
        self.brightness_slider.setRange(0, 200)
        self.brightness_slider.setValue(100)
        self.brightness_slider.valueChanged.connect(self.on_brightness_changed)
        brightness_layout.addWidget(self.brightness_slider)
        
        brightness_value_layout = QHBoxLayout()
        brightness_value_layout.addWidget(QLabel('值:'))
        self.brightness_value = QLabel('1.0')
        brightness_value_layout.addWidget(self.brightness_value)
        brightness_value_layout.addStretch()
        brightness_layout.addLayout(brightness_value_layout)
        
        brightness_group.setLayout(brightness_layout)
        layout.addWidget(brightness_group)
        
        contrast_group = QGroupBox('对比度')
        contrast_layout = QVBoxLayout()
        
        self.contrast_slider = QSlider(Qt.Horizontal)
        self.contrast_slider.setRange(0, 200)
        self.contrast_slider.setValue(100)
        self.contrast_slider.valueChanged.connect(self.on_contrast_changed)
        contrast_layout.addWidget(self.contrast_slider)
        
        contrast_value_layout = QHBoxLayout()
        contrast_value_layout.addWidget(QLabel('值:'))
        self.contrast_value = QLabel('1.0')
        contrast_value_layout.addWidget(self.contrast_value)
        contrast_value_layout.addStretch()
        contrast_layout.addLayout(contrast_value_layout)
        
        contrast_group.setLayout(contrast_layout)
        layout.addWidget(contrast_group)
        
        saturation_group = QGroupBox('饱和度')
        saturation_layout = QVBoxLayout()
        
        self.saturation_slider = QSlider(Qt.Horizontal)
        self.saturation_slider.setRange(0, 200)
        self.saturation_slider.setValue(100)
        self.saturation_slider.valueChanged.connect(self.on_saturation_changed)
        saturation_layout.addWidget(self.saturation_slider)
        
        saturation_value_layout = QHBoxLayout()
        saturation_value_layout.addWidget(QLabel('值:'))
        self.saturation_value = QLabel('1.0')
        saturation_value_layout.addWidget(self.saturation_value)
        saturation_value_layout.addStretch()
        saturation_layout.addLayout(saturation_value_layout)
        
        saturation_group.setLayout(saturation_layout)
        layout.addWidget(saturation_group)
        
        sharpness_group = QGroupBox('锐化')
        sharpness_layout = QVBoxLayout()
        
        self.sharpness_slider = QSlider(Qt.Horizontal)
        self.sharpness_slider.setRange(0, 200)
        self.sharpness_slider.setValue(100)
        self.sharpness_slider.valueChanged.connect(self.on_sharpness_changed)
        sharpness_layout.addWidget(self.sharpness_slider)
        
        sharpness_value_layout = QHBoxLayout()
        sharpness_value_layout.addWidget(QLabel('值:'))
        self.sharpness_value = QLabel('1.0')
        sharpness_value_layout.addWidget(self.sharpness_value)
        sharpness_value_layout.addStretch()
        sharpness_layout.addLayout(sharpness_value_layout)
        
        sharpness_group.setLayout(sharpness_layout)
        layout.addWidget(sharpness_group)
        
        layout.addStretch()
        
        return widget
        
    def create_resize_tab(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        size_group = QGroupBox('调整尺寸')
        size_layout = QVBoxLayout()
        
        self.current_size_label = QLabel()
        size_layout.addWidget(self.current_size_label)
        
        dimensions_layout = QHBoxLayout()
        dimensions_layout.addWidget(QLabel('宽度:'))
        self.width_spin = QSpinBox()
        self.width_spin.setRange(1, 10000)
        self.width_spin.valueChanged.connect(self.on_size_changed)
        dimensions_layout.addWidget(self.width_spin)
        
        dimensions_layout.addWidget(QLabel('高度:'))
        self.height_spin = QSpinBox()
        self.height_spin.setRange(1, 10000)
        self.height_spin.valueChanged.connect(self.on_size_changed)
        dimensions_layout.addWidget(self.height_spin)
        
        size_layout.addLayout(dimensions_layout)
        
        self.aspect_ratio_check = QCheckBox('保持宽高比')
        self.aspect_ratio_check.setChecked(True)
        size_layout.addWidget(self.aspect_ratio_check)
        
        preset_layout = QHBoxLayout()
        preset_layout.addWidget(QLabel('预设:'))
        
        preset_combo = QComboBox()
        preset_combo.addItems(['原始', '50%', '75%', '100%', '150%', '200%'])
        preset_combo.currentIndexChanged.connect(self.on_preset_changed)
        preset_layout.addWidget(preset_combo)
        
        size_layout.addLayout(preset_layout)
        
        apply_btn = QPushButton('应用尺寸')
        apply_btn.clicked.connect(self.apply_resize)
        size_layout.addWidget(apply_btn)
        
        size_group.setLayout(size_layout)
        layout.addWidget(size_group)
        
        layout.addStretch()
        
        self.update_size_info()
        
        return widget
        
    def create_crop_tab(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        crop_group = QGroupBox('裁剪')
        crop_layout = QVBoxLayout()
        
        crop_layout.addWidget(QLabel('裁剪比例:'))
        
        ratio_layout = QHBoxLayout()
        
        ratio_combo = QComboBox()
        ratio_combo.addItems(['自由比例', '1:1', '4:3', '16:9', '3:2'])
        ratio_layout.addWidget(ratio_combo)
        
        crop_layout.addLayout(ratio_layout)
        
        crop_layout.addWidget(QLabel('裁剪区域:'))
        
        crop_coords_layout = QHBoxLayout()
        
        crop_coords_layout.addWidget(QLabel('X:'))
        self.crop_x_spin = QSpinBox()
        self.crop_x_spin.setRange(0, 10000)
        crop_coords_layout.addWidget(self.crop_x_spin)
        
        crop_coords_layout.addWidget(QLabel('Y:'))
        self.crop_y_spin = QSpinBox()
        self.crop_y_spin.setRange(0, 10000)
        crop_coords_layout.addWidget(self.crop_y_spin)
        
        crop_coords_layout.addWidget(QLabel('宽度:'))
        self.crop_width_spin = QSpinBox()
        self.crop_width_spin.setRange(1, 10000)
        crop_coords_layout.addWidget(self.crop_width_spin)
        
        crop_coords_layout.addWidget(QLabel('高度:'))
        self.crop_height_spin = QSpinBox()
        self.crop_height_spin.setRange(1, 10000)
        crop_coords_layout.addWidget(self.crop_height_spin)
        
        crop_layout.addLayout(crop_coords_layout)
        
        apply_crop_btn = QPushButton('应用裁剪')
        apply_crop_btn.clicked.connect(self.apply_crop)
        crop_layout.addWidget(apply_crop_btn)
        
        crop_group.setLayout(crop_layout)
        layout.addWidget(crop_group)
        
        layout.addStretch()
        
        return widget
        
    def update_preview(self):
        if self.original_image:
            original_pixmap = self.pil_to_pixmap(self.original_image)
            self.original_label.setPixmap(original_pixmap.scaled(
                300, 300, Qt.KeepAspectRatio, Qt.SmoothTransformation
            ))
            
        if self.current_image:
            edited_pixmap = self.pil_to_pixmap(self.current_image)
            self.edited_label.setPixmap(edited_pixmap.scaled(
                300, 300, Qt.KeepAspectRatio, Qt.SmoothTransformation
            ))
            
    def pil_to_pixmap(self, pil_image):
        if pil_image.mode != 'RGB':
            pil_image = pil_image.convert('RGB')
        
        qimage = QImage(pil_image.tobytes(), 
                       pil_image.width, 
                       pil_image.height, 
                       QImage.Format_RGB888)
        return QPixmap.fromImage(qimage)
        
    def on_rotation_changed(self, value):
        self.rotation = value
        self.rotation_value.setText(f'{value}°')
        self.apply_transform()
        
    def rotate(self, angle):
        self.rotation = (self.rotation + angle) % 360
        self.rotation_slider.setValue(self.rotation)
        
    def on_flip_changed(self):
        self.flip_horizontal = self.flip_h_check.isChecked()
        self.flip_vertical = self.flip_v_check.isChecked()
        self.apply_transform()
        
    def on_brightness_changed(self, value):
        self.brightness = value / 100.0
        self.brightness_value.setText(f'{self.brightness:.2f}')
        self.apply_adjustments()
        
    def on_contrast_changed(self, value):
        self.contrast = value / 100.0
        self.contrast_value.setText(f'{self.contrast:.2f}')
        self.apply_adjustments()
        
    def on_saturation_changed(self, value):
        self.saturation = value / 100.0
        self.saturation_value.setText(f'{self.saturation:.2f}')
        self.apply_adjustments()
        
    def on_sharpness_changed(self, value):
        self.sharpness = value / 100.0
        self.sharpness_value.setText(f'{self.sharpness:.2f}')
        self.apply_adjustments()
        
    def on_size_changed(self):
        if self.aspect_ratio_check.isChecked():
            original_ratio = self.original_image.width / self.original_image.height
            if self.width_spin.hasFocus():
                self.height_spin.setValue(int(self.width_spin.value() / original_ratio))
            elif self.height_spin.hasFocus():
                self.width_spin.setValue(int(self.height_spin.value() * original_ratio))
                
    def on_preset_changed(self, index):
        if index == 0:
            self.width_spin.setValue(self.original_image.width)
            self.height_spin.setValue(self.original_image.height)
        else:
            ratios = [0.5, 0.75, 1.0, 1.5, 2.0]
            ratio = ratios[index - 1]
            self.width_spin.setValue(int(self.original_image.width * ratio))
            self.height_spin.setValue(int(self.original_image.height * ratio))
            
    def update_size_info(self):
        if self.current_image:
            self.current_size_label.setText(
                f'当前尺寸: {self.current_image.width} x {self.current_image.height}'
            )
            self.width_spin.setValue(self.current_image.width)
            self.height_spin.setValue(self.current_image.height)
            
    def apply_transform(self):
        self.current_image = self.original_image.copy()
        
        if self.rotation != 0:
            self.current_image = self.current_image.rotate(self.rotation, expand=True)
            
        if self.flip_horizontal or self.flip_vertical:
            if self.flip_horizontal and self.flip_vertical:
                self.current_image = ImageOps.mirror(ImageOps.flip(self.current_image))
            elif self.flip_horizontal:
                self.current_image = ImageOps.mirror(self.current_image)
            elif self.flip_vertical:
                self.current_image = ImageOps.flip(self.current_image)
                
        self.apply_adjustments()
        
    def apply_adjustments(self):
        if self.brightness != 1.0:
            enhancer = ImageEnhance.Brightness(self.current_image)
            self.current_image = enhancer.enhance(self.brightness)
            
        if self.contrast != 1.0:
            enhancer = ImageEnhance.Contrast(self.current_image)
            self.current_image = enhancer.enhance(self.contrast)
            
        if self.saturation != 1.0:
            enhancer = ImageEnhance.Color(self.current_image)
            self.current_image = enhancer.enhance(self.saturation)
            
        if self.sharpness != 1.0:
            enhancer = ImageEnhance.Sharpness(self.current_image)
            self.current_image = enhancer.enhance(self.sharpness)
            
        self.update_preview()
        
    def apply_resize(self):
        width = self.width_spin.value()
        height = self.height_spin.value()
        self.current_image = self.current_image.resize((width, height), Image.LANCZOS)
        self.update_size_info()
        self.update_preview()
        
    def apply_crop(self):
        x = self.crop_x_spin.value()
        y = self.crop_y_spin.value()
        width = self.crop_width_spin.value()
        height = self.crop_height_spin.value()
        
        self.current_image = self.current_image.crop((x, y, x + width, y + height))
        self.update_size_info()
        self.update_preview()
        
    def reset(self):
        self.rotation = 0
        self.rotation_slider.setValue(0)
        
        self.flip_horizontal = False
        self.flip_vertical = False
        self.flip_h_check.setChecked(False)
        self.flip_v_check.setChecked(False)
        
        self.brightness = 1.0
        self.brightness_slider.setValue(100)
        
        self.contrast = 1.0
        self.contrast_slider.setValue(100)
        
        self.saturation = 1.0
        self.saturation_slider.setValue(100)
        
        self.sharpness = 1.0
        self.sharpness_slider.setValue(100)
        
        self.current_image = self.original_image.copy()
        self.update_size_info()
        self.update_preview()
        
    def save(self):
        try:
            self.current_image.save(self.image_path)
            QMessageBox.information(self, '成功', '图片已保存！')
            self.accept()
        except Exception as e:
            QMessageBox.critical(self, '错误', f'保存失败: {str(e)}')
            
    def save_as(self):
        file_path, _ = QFileDialog.getSaveFileName(
            self, '另存为', 
            os.path.dirname(self.image_path),
            '图片文件 (*.jpg *.jpeg *.png *.bmp *.gif *.webp)'
        )
        
        if file_path:
            try:
                self.current_image.save(file_path)
                QMessageBox.information(self, '成功', '图片已保存！')
                self.accept()
            except Exception as e:
                QMessageBox.critical(self, '错误', f'保存失败: {str(e)}')
