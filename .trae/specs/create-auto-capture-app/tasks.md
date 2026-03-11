# Tasks

- [x] Task 1: 项目初始化与环境配置
  - [x] SubTask 1.1: 创建项目目录结构
  - [x] SubTask 1.2: 初始化Python项目并配置依赖（支持GPU的OpenCV、PyQt5/Pyside6、mss等）
  - [x] SubTask 1.3: 配置GPU环境检测模块

- [x] Task 2: 开发核心截图模块
  - [x] SubTask 2.1: 实现视频帧提取模块（支持GPU加速）
  - [x] SubTask 2.2: 实现窗口捕获模块（枚举窗口、绑定窗口截图）
  - [x] SubTask 2.3: 实现显示器截图模块（检测显示器、选择截图）

- [x] Task 3: 开发美化UI界面
  - [x] SubTask 3.1: 设计主界面布局（三功能选项卡）
  - [x] SubTask 3.2: 实现视频帧提取界面（文件选择、帧间隔输入、进度显示）
  - [x] SubTask 3.3: 实现窗口截图界面（窗口列表、间隔设置、开始/停止按钮）
  - [x] SubTask 3.4: 实现显示器截图界面（显示器选择、间隔设置、预览功能）

- [x] Task 4: 整合与测试
  - [x] SubTask 4.1: 整合所有模块到主程序
  - [x] SubTask 4.2: 测试GPU加速功能
  - [x] SubTask 4.3: 测试三个核心功能

# Task Dependencies
- [Task 2] depends on [Task 1]
- [Task 3] depends on [Task 1]
- [Task 4] depends on [Task 2, Task 3]
