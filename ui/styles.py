class Styles:
    MAIN_WINDOW = '''
        QMainWindow {
            background-color: #f5f7fa;
        }
    '''
    TAB_WIDGET = '''
        QTabWidget::pane {
            border: 1px solid #e4e7ed;
            background-color: #ffffff;
            border-radius: 10px;
            top: -1px;
        }
        QTabBar::tab {
            background-color: #e8ecf1;
            color: #606266;
            padding: 12px 28px;
            margin-right: 4px;
            border-top-left-radius: 8px;
            border-top-right-radius: 8px;
            min-width: 110px;
            font-size: 13px;
        }
        QTabBar::tab:selected {
            background-color: #ffffff;
            color: #409eff;
            font-weight: bold;
            border-bottom: 3px solid #409eff;
        }
        QTabBar::tab:hover:!selected {
            background-color: #d3d8de;
        }
    '''
    GROUP_BOX = '''
        QGroupBox {
            font-weight: bold;
            font-size: 13px;
            border: 1px solid #e4e7ed;
            border-radius: 10px;
            margin-top: 14px;
            padding: 18px 12px 12px 12px;
            background-color: #ffffff;
        }
        QGroupBox::title {
            subcontrol-origin: margin;
            left: 16px;
            padding: 0 10px;
            color: #409eff;
        }
    '''
    BUTTON = '''
        QPushButton {
            background-color: #ffffff;
            color: #303133;
            border: 1px solid #dcdfe6;
            padding: 10px 20px;
            border-radius: 8px;
            font-size: 13px;
            min-width: 90px;
            min-height: 36px;
        }
        QPushButton:hover {
            background-color: #ecf5ff;
            border-color: #409eff;
            color: #409eff;
        }
        QPushButton:pressed {
            background-color: #d9ecff;
        }
        QPushButton:disabled {
            background-color: #f5f7fa;
            color: #c0c4cc;
            border-color: #e4e7ed;
        }
    '''
    PRIMARY_BUTTON = '''
        QPushButton {
            background-color: #409eff;
            color: #ffffff;
            border: none;
            padding: 10px 28px;
            border-radius: 8px;
            font-size: 14px;
            font-weight: bold;
            min-width: 120px;
            min-height: 40px;
        }
        QPushButton:hover {
            background-color: #66b1ff;
        }
        QPushButton:pressed {
            background-color: #3a8ee6;
        }
        QPushButton:disabled {
            background-color: #a0cfff;
            color: #ffffff;
        }
    '''
    DANGER_BUTTON = '''
        QPushButton {
            background-color: #f56c6c;
            color: #ffffff;
            border: none;
            padding: 10px 28px;
            border-radius: 8px;
            font-size: 14px;
            font-weight: bold;
            min-width: 120px;
            min-height: 40px;
        }
        QPushButton:hover {
            background-color: #f78989;
        }
        QPushButton:pressed {
            background-color: #dd6161;
        }
        QPushButton:disabled {
            background-color: #fab6b6;
            color: #ffffff;
        }
    '''
    TOGGLE_BUTTON = '''
        QPushButton {
            background-color: #409eff;
            color: #ffffff;
            border: none;
            padding: 10px 28px;
            border-radius: 8px;
            font-size: 14px;
            font-weight: bold;
            min-width: 140px;
            min-height: 40px;
        }
        QPushButton:hover {
            background-color: #66b1ff;
        }
        QPushButton:pressed {
            background-color: #3a8ee6;
        }
    '''
    TOGGLE_BUTTON_ACTIVE = '''
        QPushButton {
            background-color: #f56c6c;
            color: #ffffff;
            border: none;
            padding: 10px 28px;
            border-radius: 8px;
            font-size: 14px;
            font-weight: bold;
            min-width: 140px;
            min-height: 40px;
        }
        QPushButton:hover {
            background-color: #f78989;
        }
        QPushButton:pressed {
            background-color: #dd6161;
        }
    '''
    LINE_EDIT = '''
        QLineEdit {
            border: 1px solid #dcdfe6;
            padding: 10px 14px;
            border-radius: 8px;
            background-color: #ffffff;
            font-size: 13px;
            min-height: 22px;
        }
        QLineEdit:focus {
            border-color: #409eff;
            outline: none;
        }
        QLineEdit:disabled {
            background-color: #f5f7fa;
            color: #c0c4cc;
        }
        QLineEdit:read-only {
            background-color: #fafafa;
        }
    '''
    LABEL = '''
        QLabel {
            color: #303133;
            font-size: 13px;
            background-color: transparent;
        }
    '''
    TITLE_LABEL = '''
        QLabel {
            color: #303133;
            font-size: 15px;
            font-weight: bold;
            background-color: transparent;
        }
    '''
    STATUS_LABEL = '''
        QLabel {
            color: #409eff;
            font-size: 14px;
            font-weight: bold;
            padding: 8px 16px;
            background-color: #ecf5ff;
            border-radius: 8px;
        }
    '''
    GPU_LABEL = '''
        QLabel {
            color: #67c23a;
            font-size: 13px;
            font-weight: bold;
            padding: 6px 14px;
            background-color: #f0f9eb;
            border-radius: 8px;
            border: 1px solid #c2e7b0;
        }
    '''
    GPU_LABEL_DISABLED = '''
        QLabel {
            color: #909399;
            font-size: 13px;
            font-weight: bold;
            padding: 6px 14px;
            background-color: #f5f7fa;
            border-radius: 8px;
            border: 1px solid #e4e7ed;
        }
    '''
    SPIN_BOX = '''
        QSpinBox {
            border: 1px solid #dcdfe6;
            padding: 8px 12px;
            border-radius: 8px;
            background-color: #ffffff;
            font-size: 13px;
            min-width: 110px;
            min-height: 22px;
        }
        QSpinBox:focus {
            border-color: #409eff;
        }
        QSpinBox::up-button {
            width: 26px;
            background-color: #f5f7fa;
            border: none;
            border-top-right-radius: 7px;
        }
        QSpinBox::down-button {
            width: 26px;
            background-color: #f5f7fa;
            border: none;
            border-bottom-right-radius: 7px;
        }
        QSpinBox::up-button:hover, QSpinBox::down-button:hover {
            background-color: #e4e7ed;
        }
        QSpinBox::up-arrow {
            width: 12px;
            height: 12px;
        }
        QSpinBox::down-arrow {
            width: 12px;
            height: 12px;
        }
    '''
    COMBO_BOX = '''
        QComboBox {
            border: 1px solid #dcdfe6;
            padding: 10px 14px;
            border-radius: 8px;
            background-color: #ffffff;
            font-size: 13px;
            min-width: 200px;
            min-height: 22px;
        }
        QComboBox:focus {
            border-color: #409eff;
        }
        QComboBox::drop-down {
            border: none;
            width: 36px;
            border-top-right-radius: 7px;
            border-bottom-right-radius: 7px;
        }
        QComboBox::down-arrow {
            width: 14px;
            height: 14px;
        }
        QComboBox QAbstractItemView {
            border: 1px solid #e4e7ed;
            background-color: #ffffff;
            selection-background-color: #ecf5ff;
            selection-color: #409eff;
            border-radius: 8px;
            padding: 6px;
        }
    '''
    TEXT_EDIT = '''
        QTextEdit {
            border: 1px solid #dcdfe6;
            border-radius: 8px;
            background-color: #ffffff;
            font-size: 13px;
            font-family: 'Microsoft YaHei', 'Segoe UI', sans-serif;
            padding: 10px;
        }
        QTextEdit:focus {
            border-color: #409eff;
        }
    '''
    PROGRESS_BAR = '''
        QProgressBar {
            border: 1px solid #e4e7ed;
            border-radius: 8px;
            background-color: #f5f7fa;
            height: 24px;
            text-align: center;
            font-size: 12px;
            font-weight: bold;
        }
        QProgressBar::chunk {
            background-color: #409eff;
            border-radius: 7px;
        }
    '''
    SCROLL_AREA = '''
        QScrollArea {
            border: 1px solid #e4e7ed;
            border-radius: 10px;
            background-color: #ffffff;
        }
        QScrollArea > QWidget > QWidget {
            background-color: #ffffff;
        }
    '''
    LIST_WIDGET = '''
        QListWidget {
            border: 1px solid #dcdfe6;
            border-radius: 8px;
            background-color: #ffffff;
            padding: 6px;
        }
        QListWidget::item {
            padding: 10px 14px;
            border-radius: 6px;
        }
        QListWidget::item:selected {
            background-color: #ecf5ff;
            color: #409eff;
        }
        QListWidget::item:hover:!selected {
            background-color: #f5f7fa;
        }
    '''
    PREVIEW_FRAME = '''
        QFrame {
            border: 2px dashed #dcdfe6;
            border-radius: 10px;
            background-color: #fafbfc;
        }
    '''
    PREVIEW_LABEL = '''
        QLabel {
            color: #909399;
            font-size: 13px;
            background-color: transparent;
        }
    '''
    PATH_LABEL = '''
        QLabel {
            color: #606266;
            font-size: 12px;
            background-color: #f5f7fa;
            padding: 10px 14px;
            border-radius: 8px;
            border: 1px solid #e4e7ed;
        }
    '''
    STATUS_BAR = '''
        QStatusBar {
            background-color: #ffffff;
            border-top: 1px solid #e4e7ed;
            padding: 6px 10px;
        }
    '''
    @staticmethod
    def get_combined_style():
        return (
            Styles.MAIN_WINDOW +
            Styles.TAB_WIDGET +
            Styles.GROUP_BOX +
            Styles.BUTTON +
            Styles.PRIMARY_BUTTON +
            Styles.DANGER_BUTTON +
            Styles.TOGGLE_BUTTON +
            Styles.TOGGLE_BUTTON_ACTIVE +
            Styles.LINE_EDIT +
            Styles.LABEL +
            Styles.TITLE_LABEL +
            Styles.STATUS_LABEL +
            Styles.GPU_LABEL +
            Styles.GPU_LABEL_DISABLED +
            Styles.SPIN_BOX +
            Styles.COMBO_BOX +
            Styles.TEXT_EDIT +
            Styles.PROGRESS_BAR +
            Styles.SCROLL_AREA +
            Styles.LIST_WIDGET +
            Styles.PREVIEW_FRAME +
            Styles.PREVIEW_LABEL +
            Styles.PATH_LABEL +
            Styles.STATUS_BAR
        )
