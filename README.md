# 相册浏览器应用

基于Python和PyQt5的桌面相册浏览器应用。

## 功能特性

- 图片浏览（缩略图网格视图和列表视图）
- 全屏查看和幻灯片播放
- 壁纸设置功能
- 图片编辑（旋转、翻转、亮度、对比度、裁剪等）
- 文件管理（拖拽、删除、排序、批量操作）
- 主题切换（浅色/深色模式）

## 安装

```bash
pip install -r requirements.txt
```

## 运行

```bash
python main.py
```

## 系统要求

- Python 3.8+
- Windows 10/11, macOS 10.15+, Linux (Ubuntu 18.04+)
- 最低2GB RAM（推荐4GB+）

## 项目结构

```
photo_browser/
├── main.py                 # 应用入口
├── requirements.txt        # 依赖包列表
├── README.md              # 项目说明
├── src/                   # 源代码目录
│   ├── app.py             # 主应用类
│   ├── main_window.py     # 主窗口类
│   ├── image_viewer.py    # 图片查看器
│   ├── thumbnail_view.py  # 缩略图视图
│   ├── image_editor.py    # 图片编辑器
│   ├── wallpaper.py       # 壁纸设置功能
│   ├── utils.py           # 工具函数
│   └── config.py          # 配置管理
├── resources/             # 资源文件
│   ├── icons/             # 图标
│   └── styles/            # 样式表
└── tests/                 # 测试代码
```

## 快捷键

- 左右箭头：上一张/下一张图片
- ESC：退出全屏
- F11：全屏模式
- Ctrl+O：打开文件夹
- Ctrl+S：保存图片
- Ctrl+Z：撤销
- Ctrl+Y：重做

## 许可证

MIT License
