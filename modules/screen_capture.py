import mss
import threading
import time
from PIL import Image
class ScreenCapture:
    def __init__(self):
        self._capture_thread = None
        self._stop_event = threading.Event()
        self._last_capture = None
        self._monitor_cache = None
        self._local = threading.local()
    def _get_sct(self):
        if not hasattr(self._local, 'sct') or self._local.sct is None:
            self._local.sct = mss.mss()
        return self._local.sct
    def get_monitor_list(self):
        try:
            sct = self._get_sct()
            monitors = []
            for i, monitor in enumerate(sct.monitors):
                if i == 0:
                    monitors.append({
                        'index': 0,
                        'is_all_monitors': True,
                        'left': monitor.get('left', 0),
                        'top': monitor.get('top', 0),
                        'width': monitor.get('width', 0),
                        'height': monitor.get('height', 0),
                        'description': '所有显示器'
                    })
                else:
                    monitors.append({
                        'index': i,
                        'is_all_monitors': False,
                        'left': monitor.get('left', 0),
                        'top': monitor.get('top', 0),
                        'width': monitor.get('width', 0),
                        'height': monitor.get('height', 0),
                        'description': f'显示器 {i}'
                    })
            self._monitor_cache = monitors
            return monitors
        except Exception:
            return []
    def capture_monitor(self, monitor_index=1):
        try:
            sct = self._get_sct()
            monitors = sct.monitors
            if monitor_index < 0 or monitor_index >= len(monitors):
                raise ValueError(f"无效的显示器索引: {monitor_index}")
            monitor = monitors[monitor_index]
            width = monitor.get('width', 0)
            height = monitor.get('height', 0)
            if width <= 0 or height <= 0:
                raise ValueError("显示器尺寸无效")
            screenshot = sct.grab(monitor)
            if screenshot is None:
                raise RuntimeError("截图返回空数据")
            img = Image.frombytes('RGB', screenshot.size, screenshot.rgb)
            self._last_capture = img
            return img
        except Exception as e:
            raise RuntimeError(f"截图失败: {str(e)}")
    def capture_region(self, left, top, width, height):
        try:
            sct = self._get_sct()
            region = {'left': left, 'top': top, 'width': width, 'height': height}
            screenshot = sct.grab(region)
            if screenshot is None:
                raise RuntimeError("区域截图返回空数据")
            img = Image.frombytes('RGB', screenshot.size, screenshot.rgb)
            self._last_capture = img
            return img
        except Exception as e:
            raise RuntimeError(f"区域截图失败: {str(e)}")
    def start_capture(self, monitor_index, interval_ms, callback, output_dir=None):
        self._stop_event.clear()
        def _capture_loop():
            capture_count = 0
            while not self._stop_event.is_set():
                try:
                    sct = self._get_sct()
                    monitors = sct.monitors
                    if monitor_index < 0 or monitor_index >= len(monitors):
                        raise ValueError(f"无效的显示器索引: {monitor_index}")
                    monitor = monitors[monitor_index]
                    screenshot = sct.grab(monitor)
                    if screenshot is None:
                        raise RuntimeError("截图返回空数据")
                    img = Image.frombytes('RGB', screenshot.size, screenshot.rgb)
                    capture_count += 1
                    if callback:
                        callback({
                            'image': img,
                            'count': capture_count,
                            'monitor_index': monitor_index,
                            'timestamp': time.time()
                        })
                except Exception as e:
                    if callback:
                        callback({'error': str(e)})
                    break
                self._stop_event.wait(interval_ms / 1000.0)
        self._capture_thread = threading.Thread(target=_capture_loop, daemon=True)
        self._capture_thread.start()
        return True
    def stop_capture(self):
        self._stop_event.set()
        return True
    def save_capture(self, output_path, image=None):
        if image is None:
            image = self._last_capture
        if image is None:
            raise ValueError("没有可保存的截图")
        image.save(output_path)
        return output_path
