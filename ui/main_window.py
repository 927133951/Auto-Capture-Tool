import sys
import os
from PyQt5.QtWidgets import QMainWindow, QTabWidget, QWidget, QLabel, QVBoxLayout, QStatusBar, QApplication
from PyQt5.QtGui import QIcon, QPixmap, QPainter, QColor, QPen, QBrush, QFont, QScreen
from PyQt5.QtCore import Qt, QSize, QRect
from .styles import Styles
from .video_tab import VideoTab
from .window_tab import WindowTab
from .screen_tab import ScreenTab
from modules.gpu_utils import GPUUtils
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("自动截取工具")
        self._calculate_window_size()
        self.setStyleSheet(Styles.get_combined_style())
        self._create_icon()
        self._init_ui()
        self._init_status_bar()
    def _calculate_window_size(self):
        screen = QApplication.primaryScreen()
        if screen:
            screen_geometry = screen.availableGeometry()
            screen_width = screen_geometry.width()
            screen_height = screen_geometry.height()
            base_min_width = 900
            base_min_height = 650
            min_width = max(base_min_width, int(screen_width * 0.35))
            min_height = max(base_min_height, int(screen_height * 0.4))
            default_width = int(screen_width * 0.5)
            default_height = int(screen_height * 0.6)
            default_width = max(default_width, min_width)
            default_height = max(default_height, min_height)
            max_width = int(screen_width * 0.85)
            max_height = int(screen_height * 0.85)
            default_width = min(default_width, max_width)
            default_height = min(default_height, max_height)
            self.setMinimumSize(min_width, min_height)
            self.resize(default_width, default_height)
        else:
            self.setMinimumSize(1150, 850)
            self.resize(1200, 900)
    def _create_icon(self):
        pixmap = QPixmap(64, 64)
        pixmap.fill(Qt.transparent)
        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.setPen(Qt.NoPen)
        painter.setBrush(QBrush(QColor(64, 158, 255)))
        painter.drawRoundedRect(4, 4, 56, 56, 12, 12)
        painter.setPen(QPen(QColor(255, 255, 255), 3))
        painter.setBrush(Qt.NoBrush)
        painter.drawRoundedRect(14, 14, 36, 28, 4, 4)
        painter.drawLine(14, 14, 32, 28)
        painter.drawLine(32, 28, 50, 14)
        painter.setBrush(QBrush(QColor(255, 255, 255)))
        painter.setPen(Qt.NoPen)
        painter.drawEllipse(20, 46, 8, 8)
        painter.drawEllipse(36, 46, 8, 8)
        painter.end()
        self.setWindowIcon(QIcon(pixmap))
        icon_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'icon.ico')
        pixmap.save(icon_path, 'ICO')
    def _init_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        self.tab_widget = QTabWidget()
        self.tab_widget.setStyleSheet(Styles.TAB_WIDGET)
        self.video_tab = VideoTab()
        self.window_tab = WindowTab()
        self.screen_tab = ScreenTab()
        self.tab_widget.addTab(self.video_tab, "视频帧提取")
        self.tab_widget.addTab(self.window_tab, "窗口截图")
        self.tab_widget.addTab(self.screen_tab, "显示器截图")
        layout.addWidget(self.tab_widget)
    def _init_status_bar(self):
        status_bar = QStatusBar()
        status_bar.setStyleSheet(Styles.STATUS_BAR)
        self.setStatusBar(status_bar)
        gpu_info = GPUUtils.get_gpu_info()
        if gpu_info['cuda_available']:
            gpu_text = f"GPU: CUDA可用 ({gpu_info['cuda_device_count']}设备)"
            self.gpu_label = QLabel(gpu_text)
            self.gpu_label.setStyleSheet(Styles.GPU_LABEL)
        else:
            gpu_text = "GPU: 不可用 (使用CPU模式)"
            self.gpu_label = QLabel(gpu_text)
            self.gpu_label.setStyleSheet(Styles.GPU_LABEL_DISABLED)
        status_bar.addPermanentWidget(self.gpu_label)
