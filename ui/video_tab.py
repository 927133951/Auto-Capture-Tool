from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, 
                             QSpinBox, QFileDialog, QGroupBox, QProgressBar, QFrame, 
                             QGridLayout, QSizePolicy, QMessageBox)
from PyQt5.QtGui import QPixmap, QImage
from PyQt5.QtCore import Qt, QTimer
from .styles import Styles
from modules.video_capture import VideoCapture
from modules import config
import os
import time
class VideoTab(QWidget):
    def __init__(self):
        super().__init__()
        self.video_path = ""
        self.output_dir = ""
        self.video_capture = VideoCapture()
        self.is_extracting = False
        self._pending_progress = None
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
        video_label = QLabel("视频文件:")
        video_label.setStyleSheet(Styles.LABEL)
        video_label.setMinimumWidth(80)
        settings_layout.addWidget(video_label, 0, 0)
        self.video_path_label = QLabel("未选择视频文件")
        self.video_path_label.setStyleSheet(Styles.PATH_LABEL)
        self.video_path_label.setMinimumWidth(500)
        self.video_path_label.setWordWrap(True)
        settings_layout.addWidget(self.video_path_label, 0, 1)
        self.select_video_btn = QPushButton("选择视频")
        self.select_video_btn.setStyleSheet(Styles.BUTTON)
        self.select_video_btn.setMinimumWidth(120)
        self.select_video_btn.clicked.connect(self._select_video)
        settings_layout.addWidget(self.select_video_btn, 0, 2)
        interval_label = QLabel("帧间隔:")
        interval_label.setStyleSheet(Styles.LABEL)
        interval_label.setMinimumWidth(80)
        settings_layout.addWidget(interval_label, 1, 0)
        interval_layout = QHBoxLayout()
        self.interval_spin = QSpinBox()
        self.interval_spin.setStyleSheet(Styles.SPIN_BOX)
        self.interval_spin.setRange(1, 1000)
        self.interval_spin.setValue(config.get_video_interval())
        self.interval_spin.setMinimumWidth(150)
        self.interval_spin.valueChanged.connect(self._on_interval_changed)
        interval_layout.addWidget(self.interval_spin)
        interval_unit = QLabel("帧")
        interval_unit.setStyleSheet(Styles.LABEL)
        interval_layout.addWidget(interval_unit)
        interval_layout.addStretch()
        settings_layout.addLayout(interval_layout, 1, 1, 1, 2)
        output_label = QLabel("输出目录:")
        output_label.setStyleSheet(Styles.LABEL)
        output_label.setMinimumWidth(80)
        settings_layout.addWidget(output_label, 2, 0)
        self.output_path_label = QLabel("未选择输出目录")
        self.output_path_label.setStyleSheet(Styles.PATH_LABEL)
        self.output_path_label.setMinimumWidth(500)
        self.output_path_label.setWordWrap(True)
        settings_layout.addWidget(self.output_path_label, 2, 1)
        self.select_output_btn = QPushButton("选择目录")
        self.select_output_btn.setStyleSheet(Styles.BUTTON)
        self.select_output_btn.setMinimumWidth(120)
        self.select_output_btn.clicked.connect(self._select_output)
        settings_layout.addWidget(self.select_output_btn, 2, 2)
        settings_layout.setColumnStretch(1, 1)
        main_layout.addWidget(settings_group)
        control_group = QGroupBox("控制")
        control_group.setStyleSheet(Styles.GROUP_BOX)
        control_layout = QHBoxLayout(control_group)
        control_layout.setContentsMargins(20, 30, 20, 20)
        control_layout.setSpacing(20)
        self.toggle_btn = QPushButton("开始提取")
        self.toggle_btn.setStyleSheet(Styles.TOGGLE_BUTTON)
        self.toggle_btn.setMinimumWidth(160)
        self.toggle_btn.clicked.connect(self._toggle_extract)
        control_layout.addWidget(self.toggle_btn)
        control_layout.addStretch()
        main_layout.addWidget(control_group)
        progress_group = QGroupBox("进度")
        progress_group.setStyleSheet(Styles.GROUP_BOX)
        progress_layout = QVBoxLayout(progress_group)
        progress_layout.setContentsMargins(20, 30, 20, 20)
        progress_layout.setSpacing(12)
        self.progress_bar = QProgressBar()
        self.progress_bar.setStyleSheet(Styles.PROGRESS_BAR)
        self.progress_bar.setMinimumHeight(30)
        self.progress_bar.setValue(0)
        progress_layout.addWidget(self.progress_bar)
        progress_info_layout = QHBoxLayout()
        self.progress_label = QLabel("就绪")
        self.progress_label.setStyleSheet(Styles.STATUS_LABEL)
        progress_info_layout.addWidget(self.progress_label)
        progress_info_layout.addStretch()
        progress_layout.addLayout(progress_info_layout)
        main_layout.addWidget(progress_group)
        preview_group = QGroupBox("预览")
        preview_group.setStyleSheet(Styles.GROUP_BOX)
        preview_layout = QVBoxLayout(preview_group)
        preview_layout.setContentsMargins(20, 30, 20, 20)
        self.preview_frame = QFrame()
        self.preview_frame.setStyleSheet(Styles.PREVIEW_FRAME)
        self.preview_frame.setMinimumHeight(220)
        self.preview_frame.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        preview_inner_layout = QVBoxLayout(self.preview_frame)
        self.preview_label = QLabel("等待提取帧...")
        self.preview_label.setStyleSheet(Styles.PREVIEW_LABEL)
        self.preview_label.setAlignment(Qt.AlignCenter)
        self.preview_label.setScaledContents(False)
        preview_inner_layout.addWidget(self.preview_label)
        preview_layout.addWidget(self.preview_frame)
        main_layout.addWidget(preview_group, 1)
        self._progress_timer = QTimer(self)
        self._progress_timer.timeout.connect(self._update_progress_ui)
        self._progress_timer.start(50)
    def _load_config(self):
        saved_dir = config.get_video_output_dir()
        if saved_dir and os.path.exists(saved_dir):
            self.output_dir = saved_dir
            self.output_path_label.setText(saved_dir)
    def _on_interval_changed(self, value):
        config.set_video_interval(value)
    def _select_video(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "选择视频文件", "",
            "视频文件 (*.mp4 *.avi *.mkv *.mov *.flv *.wmv);;所有文件 (*.*)"
        )
        if file_path:
            self.video_path = file_path
            self.video_path_label.setText(file_path)
    def _select_output(self):
        start_dir = self.output_dir if self.output_dir and os.path.exists(self.output_dir) else ""
        dir_path = QFileDialog.getExistingDirectory(self, "选择输出目录", start_dir)
        if dir_path:
            self.output_dir = dir_path
            self.output_path_label.setText(dir_path)
            config.set_video_output_dir(dir_path)
    def _toggle_extract(self):
        if self.is_extracting:
            self._stop_extract()
        else:
            self._start_extract()
    def _start_extract(self):
        if not self.video_path:
            QMessageBox.warning(self, "警告", "请先选择视频文件")
            return
        if not self.output_dir:
            QMessageBox.warning(self, "警告", "请先选择输出目录")
            return
        try:
            self.video_capture.open_video(self.video_path)
            interval = self.interval_spin.value()
            self.is_extracting = True
            self.toggle_btn.setText("停止提取")
            self.toggle_btn.setStyleSheet(Styles.TOGGLE_BUTTON_ACTIVE)
            self.progress_bar.setValue(0)
            self.progress_label.setText("正在提取...")
            self.video_capture.extract_frames(self.output_dir, interval, self._on_progress)
        except Exception as e:
            QMessageBox.critical(self, "错误", f"无法打开视频: {str(e)}")
    def _stop_extract(self):
        self.video_capture.stop_extract()
        self.is_extracting = False
        self.toggle_btn.setText("开始提取")
        self.toggle_btn.setStyleSheet(Styles.TOGGLE_BUTTON)
        self.progress_label.setText("已停止")
    def _on_progress(self, progress):
        self._pending_progress = progress
    def _update_progress_ui(self):
        if self._pending_progress is None:
            return
        progress = self._pending_progress
        self._pending_progress = None
        if progress.get('completed'):
            self.is_extracting = False
            self.toggle_btn.setText("开始提取")
            self.toggle_btn.setStyleSheet(Styles.TOGGLE_BUTTON)
            self.progress_bar.setValue(100)
            self.progress_label.setText(f"完成! 共提取 {progress.get('total_extracted', 0)} 帧")
            return
        if progress.get('error'):
            self.is_extracting = False
            self.toggle_btn.setText("开始提取")
            self.toggle_btn.setStyleSheet(Styles.TOGGLE_BUTTON)
            self.progress_label.setText(f"错误: {progress['error']}")
            return
        percent = progress.get('progress_percent', 0)
        self.progress_bar.setValue(int(percent))
        self.progress_label.setText(
            f"进度: {percent}% | 已提取: {progress.get('extracted_count', 0)} 帧"
        )
        output_path = progress.get('output_path')
        if output_path and os.path.exists(output_path):
            self._update_preview(output_path)
    def _update_preview(self, image_path):
        try:
            pixmap = QPixmap(image_path)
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
        self.video_capture.close()
        self._progress_timer.stop()
        event.accept()
