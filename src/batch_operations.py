import os
import re
from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QSpinBox, QComboBox, QLineEdit,
                             QCheckBox, QFileDialog, QMessageBox, QProgressBar,
                             QGroupBox, QTableWidget, QTableWidgetItem, QHeaderView,
                             QTabWidget, QDoubleSpinBox)
from PyQt5.QtCore import Qt, QThread, pyqtSignal
from PIL import Image

class BatchOperationDialog(QDialog):
    def __init__(self, image_paths, parent=None):
        super().__init__(parent)
        self.image_paths = image_paths
        self.init_ui()
        
    def init_ui(self):
        self.setWindowTitle('批量操作')
        self.setMinimumSize(600, 400)
        
        layout = QVBoxLayout(self)
        
        tabs = QTabWidget()
        
        rename_tab = self.create_rename_tab()
        convert_tab = self.create_convert_tab()
        resize_tab = self.create_resize_tab()
        
        tabs.addTab(rename_tab, '批量重命名')
        tabs.addTab(convert_tab, '批量转换')
        tabs.addTab(resize_tab, '批量调整大小')
        
        layout.addWidget(tabs)
        
        button_layout = QHBoxLayout()
        
        cancel_btn = QPushButton('取消')
        cancel_btn.clicked.connect(self.reject)
        button_layout.addWidget(cancel_btn)
        
        apply_btn = QPushButton('应用')
        apply_btn.clicked.connect(self.apply_operation)
        button_layout.addWidget(apply_btn)
        
        layout.addLayout(button_layout)
        
    def create_rename_tab(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        pattern_group = QGroupBox('重命名模式')
        pattern_layout = QVBoxLayout()
        
        pattern_input_layout = QHBoxLayout()
        pattern_input_layout.addWidget(QLabel('文件名模式:'))
        self.pattern_input = QLineEdit('image_{:03d}')
        pattern_input_layout.addWidget(self.pattern_input)
        pattern_layout.addLayout(pattern_input_layout)
        
        pattern_help = QLabel('使用 {:03d} 表示数字序号，例如: image_{:03d} -> image_001')
        pattern_help.setStyleSheet('color: gray; font-size: 10px;')
        pattern_layout.addWidget(pattern_help)
        
        start_num_layout = QHBoxLayout()
        start_num_layout.addWidget(QLabel('起始序号:'))
        self.start_num_spin = QSpinBox()
        self.start_num_spin.setRange(1, 9999)
        self.start_num_spin.setValue(1)
        start_num_layout.addWidget(self.start_num_spin)
        start_num_layout.addStretch()
        pattern_layout.addLayout(start_num_layout)
        
        pattern_group.setLayout(pattern_layout)
        layout.addWidget(pattern_group)
        
        preview_group = QGroupBox('预览')
        preview_layout = QVBoxLayout()
        
        self.preview_table = QTableWidget()
        self.preview_table.setColumnCount(2)
        self.preview_table.setHorizontalHeaderLabels(['原文件名', '新文件名'])
        self.preview_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.preview_table.verticalHeader().setVisible(False)
        preview_layout.addWidget(self.preview_table)
        
        preview_btn = QPushButton('生成预览')
        preview_btn.clicked.connect(self.generate_rename_preview)
        preview_layout.addWidget(preview_btn)
        
        preview_group.setLayout(preview_layout)
        layout.addWidget(preview_group)
        
        return widget
        
    def create_convert_tab(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        format_group = QGroupBox('转换格式')
        format_layout = QVBoxLayout()
        
        format_label_layout = QHBoxLayout()
        format_label_layout.addWidget(QLabel('目标格式:'))
        
        self.format_combo = QComboBox()
        self.format_combo.addItems(['JPEG', 'PNG', 'BMP', 'WEBP'])
        format_label_layout.addWidget(self.format_combo)
        
        format_label_layout.addStretch()
        format_layout.addLayout(format_label_layout)
        
        quality_layout = QHBoxLayout()
        quality_layout.addWidget(QLabel('质量 (1-100):'))
        self.quality_spin = QSpinBox()
        self.quality_spin.setRange(1, 100)
        self.quality_spin.setValue(95)
        quality_layout.addWidget(self.quality_spin)
        quality_layout.addStretch()
        format_layout.addLayout(quality_layout)
        
        self.keep_original_check = QCheckBox('保留原文件')
        self.keep_original_check.setChecked(True)
        format_layout.addWidget(self.keep_original_check)
        
        format_group.setLayout(format_layout)
        layout.addWidget(format_group)
        
        preview_group = QGroupBox('预览')
        preview_layout = QVBoxLayout()
        
        self.convert_preview_table = QTableWidget()
        self.convert_preview_table.setColumnCount(2)
        self.convert_preview_table.setHorizontalHeaderLabels(['原文件', '目标文件'])
        self.convert_preview_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.convert_preview_table.verticalHeader().setVisible(False)
        preview_layout.addWidget(self.convert_preview_table)
        
        convert_preview_btn = QPushButton('生成预览')
        convert_preview_btn.clicked.connect(self.generate_convert_preview)
        preview_layout.addWidget(convert_preview_btn)
        
        preview_group.setLayout(preview_layout)
        layout.addWidget(preview_group)
        
        return widget
        
    def create_resize_tab(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        size_group = QGroupBox('调整大小')
        size_layout = QVBoxLayout()
        
        mode_layout = QHBoxLayout()
        mode_layout.addWidget(QLabel('调整模式:'))
        
        self.resize_mode_combo = QComboBox()
        self.resize_mode_combo.addItems(['按比例', '固定宽度', '固定高度', '固定尺寸'])
        self.resize_mode_combo.currentIndexChanged.connect(self.on_resize_mode_changed)
        mode_layout.addWidget(self.resize_mode_combo)
        
        mode_layout.addStretch()
        size_layout.addLayout(mode_layout)
        
        self.width_layout = QHBoxLayout()
        self.width_layout.addWidget(QLabel('宽度:'))
        self.width_spin = QSpinBox()
        self.width_spin.setRange(1, 10000)
        self.width_spin.setValue(800)
        self.width_layout.addWidget(self.width_spin)
        self.width_layout.addWidget(QLabel('像素'))
        self.width_layout.addStretch()
        
        self.height_layout = QHBoxLayout()
        self.height_layout.addWidget(QLabel('高度:'))
        self.height_spin = QSpinBox()
        self.height_spin.setRange(1, 10000)
        self.height_spin.setValue(600)
        self.height_layout.addWidget(self.height_spin)
        self.height_layout.addWidget(QLabel('像素'))
        self.height_layout.addStretch()
        
        self.ratio_layout = QHBoxLayout()
        self.ratio_layout.addWidget(QLabel('比例:'))
        self.ratio_spin = QDoubleSpinBox()
        self.ratio_spin.setRange(0.01, 10.0)
        self.ratio_spin.setSingleStep(0.1)
        self.ratio_spin.setValue(0.5)
        self.ratio_layout.addWidget(self.ratio_spin)
        self.ratio_layout.addStretch()
        
        size_layout.addLayout(self.width_layout)
        size_layout.addLayout(self.height_layout)
        size_layout.addLayout(self.ratio_layout)
        
        self.aspect_ratio_check = QCheckBox('保持宽高比')
        self.aspect_ratio_check.setChecked(True)
        size_layout.addWidget(self.aspect_ratio_check)
        
        size_group.setLayout(size_layout)
        layout.addWidget(size_group)
        
        self.on_resize_mode_changed(0)
        
        return widget
        
    def on_resize_mode_changed(self, index):
        if index == 0:
            self.width_layout.setEnabled(False)
            self.height_layout.setEnabled(False)
            self.ratio_layout.setEnabled(True)
        elif index == 1:
            self.width_layout.setEnabled(True)
            self.height_layout.setEnabled(False)
            self.ratio_layout.setEnabled(False)
        elif index == 2:
            self.width_layout.setEnabled(False)
            self.height_layout.setEnabled(True)
            self.ratio_layout.setEnabled(False)
        else:
            self.width_layout.setEnabled(True)
            self.height_layout.setEnabled(True)
            self.ratio_layout.setEnabled(False)
            
    def generate_rename_preview(self):
        pattern = self.pattern_input.text()
        start_num = self.start_num_spin.value()
        
        self.preview_table.setRowCount(len(self.image_paths))
        
        for i, image_path in enumerate(self.image_paths):
            original_name = os.path.basename(image_path)
            new_name = pattern.format(start_num + i)
            ext = os.path.splitext(original_name)[1]
            new_name = new_name + ext
            
            self.preview_table.setItem(i, 0, QTableWidgetItem(original_name))
            self.preview_table.setItem(i, 1, QTableWidgetItem(new_name))
            
    def generate_convert_preview(self):
        target_format = self.format_combo.currentText().lower()
        
        self.convert_preview_table.setRowCount(len(self.image_paths))
        
        for i, image_path in enumerate(self.image_paths):
            original_name = os.path.basename(image_path)
            base_name = os.path.splitext(original_name)[0]
            new_name = f'{base_name}.{target_format}'
            
            self.convert_preview_table.setItem(i, 0, QTableWidgetItem(original_name))
            self.convert_preview_table.setItem(i, 1, QTableWidgetItem(new_name))
            
    def apply_operation(self):
        current_tab = self.sender().parent().parent().currentIndex()
        
        if current_tab == 0:
            self.apply_rename()
        elif current_tab == 1:
            self.apply_convert()
        elif current_tab == 2:
            self.apply_resize()
            
    def apply_rename(self):
        pattern = self.pattern_input.text()
        start_num = self.start_num_spin.value()
        
        success_count = 0
        for i, image_path in enumerate(self.image_paths):
            try:
                directory = os.path.dirname(image_path)
                new_name = pattern.format(start_num + i)
                ext = os.path.splitext(image_path)[1]
                new_path = os.path.join(directory, new_name + ext)
                
                if os.path.exists(new_path):
                    QMessageBox.warning(self, '警告', f'文件 {new_name + ext} 已存在，跳过')
                    continue
                    
                os.rename(image_path, new_path)
                success_count += 1
            except Exception as e:
                QMessageBox.warning(self, '错误', f'重命名 {os.path.basename(image_path)} 失败: {str(e)}')
                
        QMessageBox.information(self, '完成', f'成功重命名 {success_count}/{len(self.image_paths)} 个文件')
        self.accept()
        
    def apply_convert(self):
        target_format = self.format_combo.currentText().lower()
        quality = self.quality_spin.value()
        keep_original = self.keep_original_check.isChecked()
        
        success_count = 0
        for image_path in self.image_paths:
            try:
                with Image.open(image_path) as img:
                    directory = os.path.dirname(image_path)
                    base_name = os.path.splitext(os.path.basename(image_path))[0]
                    new_path = os.path.join(directory, f'{base_name}.{target_format}')
                    
                    if os.path.exists(new_path):
                        QMessageBox.warning(self, '警告', f'文件 {os.path.basename(new_path)} 已存在，跳过')
                        continue
                        
                    if target_format == 'jpeg':
                        img = img.convert('RGB')
                        img.save(new_path, 'JPEG', quality=quality)
                    elif target_format == 'png':
                        img.save(new_path, 'PNG')
                    elif target_format == 'bmp':
                        img.save(new_path, 'BMP')
                    elif target_format == 'webp':
                        img.save(new_path, 'WEBP', quality=quality)
                        
                    if not keep_original:
                        os.remove(image_path)
                        
                    success_count += 1
            except Exception as e:
                QMessageBox.warning(self, '错误', f'转换 {os.path.basename(image_path)} 失败: {str(e)}')
                
        QMessageBox.information(self, '完成', f'成功转换 {success_count}/{len(self.image_paths)} 个文件')
        self.accept()
        
    def apply_resize(self):
        mode = self.resize_mode_combo.currentIndex()
        keep_aspect = self.aspect_ratio_check.isChecked()
        
        success_count = 0
        for image_path in self.image_paths:
            try:
                with Image.open(image_path) as img:
                    if mode == 0:
                        ratio = self.ratio_spin.value()
                        new_width = int(img.width * ratio)
                        new_height = int(img.height * ratio)
                    elif mode == 1:
                        new_width = self.width_spin.value()
                        if keep_aspect:
                            ratio = new_width / img.width
                            new_height = int(img.height * ratio)
                        else:
                            new_height = img.height
                    elif mode == 2:
                        new_height = self.height_spin.value()
                        if keep_aspect:
                            ratio = new_height / img.height
                            new_width = int(img.width * ratio)
                        else:
                            new_width = img.width
                    else:
                        new_width = self.width_spin.value()
                        new_height = self.height_spin.value()
                        
                    resized_img = img.resize((new_width, new_height), Image.LANCZOS)
                    resized_img.save(image_path)
                    
                    success_count += 1
            except Exception as e:
                QMessageBox.warning(self, '错误', f'调整 {os.path.basename(image_path)} 失败: {str(e)}')
                
        QMessageBox.information(self, '完成', f'成功调整 {success_count}/{len(self.image_paths)} 个文件')
        self.accept()
