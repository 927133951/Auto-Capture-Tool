from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, 
                             QSpinBox, QFileDialog, QGroupBox, QFrame, QComboBox,
                             QGridLayout, QSizePolicy, QMessageBox)
from PyQt5.QtGui import QPixmap, QImage
from PyQt5.QtCore import Qt, QTimer
from .styles import Styles
from modules.window_capture import WindowCapture
from modules import config
import os
import time
import threading
class WindowTab(QWidget):
    def __init__(self):
        super().__init__()
        self.output_dir = ""
        self.window_capture = WindowCapture()
        self.is_capturing = False
        self._pending_capture = None
        self._capture_mutex = threading.Lock()
        self._init_ui()
        self._load_config()
    def _init_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(18)
        settings_group = QGroupBox("设置")
        settings_group.setStyleSheet(Styles.GROUP_BOX)
        settings_layout = QGridLayout(settings_group)
        settings_layout.setSpacing(16)
        settings_layout.setContentsMargins(20, 30, 20, 20)
        window_label = QLabel("目标窗口:")
        window_label.setStyleSheet(Styles.LABEL)
        window_label.setMinimumWidth(80)
        settings_layout.addWidget(window_label, 0, 0)
        window_select_layout = QHBoxLayout()
        self.window_combo = QComboBox()
        self.window_combo.setStyleSheet(Styles.COMBO_BOX)
        self.window_combo.setMinimumWidth(450)
        window_select_layout.addWidget(self.window_combo)
        self.refresh_btn = QPushButton("刷新列表")
        self.refresh_btn.setStyleSheet(Styles.BUTTON)
        self.refresh_btn.setMinimumWidth(120)
        self.refresh_btn.clicked.connect(self._refresh_windows)
        window_select_layout.addWidget(self.refresh_btn)
        settings_layout.addLayout(window_select_layout, 0, 1, 1, 2)
        interval_label = QLabel("截图间隔:")
        interval_label.setStyleSheet(Styles.LABEL)
        interval_label.setMinimumWidth(80)
        settings_layout.addWidget(interval_label, 1, 0)
        interval_layout = QHBoxLayout()
        self.interval_spin = QSpinBox()
        self.interval_spin.setStyleSheet(Styles.SPIN_BOX)
        self.interval_spin.setRange(100, 60000)
        self.interval_spin.setValue(config.get_window_interval())
        self.interval_spin.setSingleStep(100)
        self.interval_spin.setMinimumWidth(150)
        self.interval_spin.valueChanged.connect(self._on_interval_changed)
        interval_layout.addWidget(self.interval_spin)
        interval_unit = QLabel("毫秒")
        interval_unit.setStyleSheet(Styles.LABEL)
        interval_layout.addWidget(interval_unit)
        interval_layout.addStretch()
        settings_layout.addLayout(interval_layout, 1, 1, 1, 2)
        output_label = QLabel("输出目录:")
        output_label.setStyleSheet(Styles.LABEL)
        output_label.setMinimumWidth(80)
        settings_layout.addWidget(output_label, 2, 0)
        output_select_layout = QHBoxLayout()
        self.output_path_label = QLabel("未选择输出目录")
        self.output_path_label.setStyleSheet(Styles.PATH_LABEL)
        self.output_path_label.setMinimumWidth(450)
        self.output_path_label.setWordWrap(True)
        output_select_layout.addWidget(self.output_path_label)
        self.select_output_btn = QPushButton("选择目录")
        self.select_output_btn.setStyleSheet(Styles.BUTTON)
        self.select_output_btn.setMinimumWidth(120)
        self.select_output_btn.clicked.connect(self._select_output)
        output_select_layout.addWidget(self.select_output_btn)
        settings_layout.addLayout(output_select_layout, 2, 1, 1, 2)
        settings_layout.setColumnStretch(1, 1)
        main_layout.addWidget(settings_group)
        control_group = QGroupBox("控制")
        control_group.setStyleSheet(Styles.GROUP_BOX)
        control_layout = QHBoxLayout(control_group)
        control_layout.setContentsMargins(20, 30, 20, 20)
        control_layout.setSpacing(20)
        self.toggle_btn = QPushButton("开始截图")
        self.toggle_btn.setStyleSheet(Styles.TOGGLE_BUTTON)
        self.toggle_btn.setMinimumWidth(160)
        self.toggle_btn.clicked.connect(self._toggle_capture)
        control_layout.addWidget(self.toggle_btn)
        control_layout.addStretch()
        main_layout.addWidget(control_group)
        status_group = QGroupBox("状态")
        status_group.setStyleSheet(Styles.GROUP_BOX)
        status_layout = QHBoxLayout(status_group)
        status_layout.setContentsMargins(20, 30, 20, 20)
        status_label = QLabel("已截图数量:")
        status_label.setStyleSheet(Styles.LABEL)
        status_layout.addWidget(status_label)
        self.count_label = QLabel("0")
        self.count_label.setStyleSheet(Styles.STATUS_LABEL)
        status_layout.addWidget(self.count_label)
        status_layout.addStretch()
        main_layout.addWidget(status_group)
        preview_group = QGroupBox("预览")
        preview_group.setStyleSheet(Styles.GROUP_BOX)
        preview_layout = QVBoxLayout(preview_group)
        preview_layout.setContentsMargins(20, 30, 20, 20)
        self.preview_frame = QFrame()
        self.preview_frame.setStyleSheet(Styles.PREVIEW_FRAME)
        self.preview_frame.setMinimumHeight(220)
        self.preview_frame.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        preview_inner_layout = QVBoxLayout(self.preview_frame)
        self.preview_label = QLabel("等待截图...")
        self.preview_label.setStyleSheet(Styles.PREVIEW_LABEL)
        self.preview_label.setAlignment(Qt.AlignCenter)
        preview_inner_layout.addWidget(self.preview_label)
        preview_layout.addWidget(self.preview_frame)
        main_layout.addWidget(preview_group, 1)
        self._capture_timer = QTimer(self)
        self._capture_timer.timeout.connect(self._update_capture_ui)
        self._capture_timer.start(50)
        self._refresh_windows()
    def _load_config(self):
        saved_dir = config.get_window_output_dir()
        if saved_dir and os.path.exists(saved_dir):
            self.output_dir = saved_dir
            self.output_path_label.setText(saved_dir)
    def _on_interval_changed(self, value):
        config.set_window_interval(value)
    def _refresh_windows(self):
        self.window_combo.clear()
        try:
            windows = self.window_capture.get_window_list()
            for win in windows:
                self.window_combo.addItem(win['title'], win['hwnd'])
            if self.window_combo.count() == 0:
                self.window_combo.addItem("未找到可用窗口", None)
        except Exception as e:
            self.window_combo.addItem(f"获取窗口失败: {str(e)}", None)
    def _select_output(self):
        start_dir = self.output_dir if self.output_dir and os.path.exists(self.output_dir) else ""
        dir_path = QFileDialog.getExistingDirectory(self, "选择输出目录", start_dir)
        if dir_path:
            self.output_dir = dir_path
            self.output_path_label.setText(dir_path)
            config.set_window_output_dir(dir_path)
    def _toggle_capture(self):
        if self.is_capturing:
            self._stop_capture()
        else:
            self._start_capture()
    def _start_capture(self):
        if self.window_combo.currentData() is None:
            QMessageBox.warning(self, "警告", "请先选择目标窗口")
            return
        if not self.output_dir:
            QMessageBox.warning(self, "警告", "请先选择输出目录")
            return
        hwnd = self.window_combo.currentData()
        interval = self.interval_spin.value()
        self.is_capturing = True
        self.toggle_btn.setText("停止截图")
        self.toggle_btn.setStyleSheet(Styles.TOGGLE_BUTTON_ACTIVE)
        self.count_label.setText("0")
        self.window_capture.start_capture(hwnd, interval, self._on_capture, self.output_dir)
    def _stop_capture(self):
        self.window_capture.stop_capture()
        self.is_capturing = False
        self.toggle_btn.setText("开始截图")
        self.toggle_btn.setStyleSheet(Styles.TOGGLE_BUTTON)
    def _on_capture(self, data):
        with self._capture_mutex:
            self._pending_capture = data
    def _update_capture_ui(self):
        with self._capture_mutex:
            if self._pending_capture is None:
                return
            data = self._pending_capture
            self._pending_capture = None
        if data.get('error'):
            self.is_capturing = False
            self.toggle_btn.setText("开始截图")
            self.toggle_btn.setStyleSheet(Styles.TOGGLE_BUTTON)
            QMessageBox.critical(self, "截图错误", f"截图失败: {data['error']}")
            return
        image = data.get('image')
        count = data.get('count', 0)
        self.count_label.setText(str(count))
        if image and self.output_dir:
            try:
                timestamp = time.strftime("%Y%m%d_%H%M%S")
                filename = f"window_{timestamp}_{count:04d}.png"
                output_path = os.path.join(self.output_dir, filename)
                image.save(output_path)
                self._update_preview(image)
            except Exception:
                pass
    def _update_preview(self, image):
        try:
            from io import BytesIO
            buffer = BytesIO()
            image.save(buffer, format='PNG')
            buffer.seek(0)
            qimage = QImage.fromData(buffer.getvalue())
            pixmap = QPixmap.fromImage(qimage)
            if not pixmap.isNull():
                scaled = pixmap.scaled(
                    self.preview_label.size(),
                    Qt.KeepAspectRatio,
                    Qt.SmoothTransformation
                )
                self.preview_label.setPixmap(scaled)
        except Exception:
            pass
    def closeEvent(self, event):
        self.window_capture.stop_capture()
        self._capture_timer.stop()
        event.accept()
