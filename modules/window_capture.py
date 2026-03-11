import win32gui
import win32ui
import win32con
import ctypes
from ctypes import windll, create_string_buffer, Structure, byref, sizeof
from ctypes.wintypes import LONG, DWORD
import threading
import time
from PIL import Image
import mss
class BITMAPINFOHEADER(Structure):
    _fields_ = [
        ('biSize', DWORD),
        ('biWidth', LONG),
        ('biHeight', LONG),
        ('biPlanes', ctypes.c_ushort),
        ('biBitCount', ctypes.c_ushort),
        ('biCompression', DWORD),
        ('biSizeImage', DWORD),
        ('biXPelsPerMeter', LONG),
        ('biYPelsPerMeter', LONG),
        ('biClrUsed', DWORD),
        ('biClrImportant', DWORD),
    ]
class BITMAPINFO(Structure):
    _fields_ = [
        ('bmiHeader', BITMAPINFOHEADER),
        ('bmiColors', DWORD * 3),
    ]
class WindowCapture:
    PW_RENDERFULLCONTENT = 2
    def __init__(self, window_title=None):
        self.window_title = window_title
        self.hwnd = None
        self._capture_thread = None
        self._stop_event = threading.Event()
        self._last_capture = None
        self._local = threading.local()
        self._last_rect = None
        self._last_width = 800
        self._last_height = 600
    def _get_sct(self):
        if not hasattr(self._local, 'sct') or self._local.sct is None:
            self._local.sct = mss.mss()
        return self._local.sct
    def find_window(self, window_title=None):
        if window_title:
            self.window_title = window_title
        def callback(hwnd, hwnd_list):
            if win32gui.IsWindow(hwnd):
                title = win32gui.GetWindowText(hwnd)
                if title:
                    hwnd_list.append((hwnd, title))
            return True
        hwnd_list = []
        win32gui.EnumWindows(callback, hwnd_list)
        for hwnd, title in hwnd_list:
            if self.window_title and self.window_title.lower() in title.lower():
                self.hwnd = hwnd
                return hwnd
        return None
    def get_window_list(self):
        def callback(hwnd, hwnd_list):
            if win32gui.IsWindow(hwnd):
                title = win32gui.GetWindowText(hwnd)
                if title:
                    hwnd_list.append({'hwnd': hwnd, 'title': title})
            return True
        hwnd_list = []
        win32gui.EnumWindows(callback, hwnd_list)
        return hwnd_list
    def _get_window_rect(self):
        try:
            rect = win32gui.GetWindowRect(self.hwnd)
            return rect
        except Exception:
            return self._last_rect if self._last_rect else (0, 0, 800, 600)
    def _is_window_minimized(self):
        try:
            placement = win32gui.GetWindowPlacement(self.hwnd)
            return placement[1] == win32con.SW_SHOWMINIMIZED
        except Exception:
            return False
    def capture_window(self, hwnd=None):
        if hwnd:
            self.hwnd = hwnd
        if not self.hwnd:
            raise ValueError("窗口句柄未设置")
        if not win32gui.IsWindow(self.hwnd):
            raise ValueError("无效的窗口句柄，窗口可能已关闭")
        try:
            was_minimized = self._is_window_minimized()
            if was_minimized:
                win32gui.ShowWindow(self.hwnd, win32con.SW_SHOWNOACTIVATE)
                time.sleep(0.15)
            left, top, right, bottom = self._get_window_rect()
            width = right - left
            height = bottom - top
            if width <= 0 or height <= 0:
                width, height = self._last_width, self._last_height
                left, top = 0, 0
            self._last_width = width
            self._last_height = height
            self._last_rect = (left, top, right, bottom)
            img = self._capture_with_printwindow(width, height)
            if img is None:
                img = self._capture_with_bitblt(width, height)
            if img is None:
                img = self._capture_with_mss(left, top, width, height)
            if was_minimized:
                win32gui.ShowWindow(self.hwnd, win32con.SW_MINIMIZE)
            if img is None:
                raise RuntimeError("所有截图方法均失败")
            self._last_capture = img
            return img
        except Exception as e:
            raise RuntimeError(f"截图失败: {str(e)}")
    def _capture_with_printwindow(self, width, height):
        try:
            hwndDC = windll.user32.GetWindowDC(self.hwnd)
            if not hwndDC:
                return None
            memDC = windll.gdi32.CreateCompatibleDC(hwndDC)
            if not memDC:
                windll.user32.ReleaseDC(self.hwnd, hwndDC)
                return None
            bitmap = windll.gdi32.CreateCompatibleBitmap(hwndDC, width, height)
            if not bitmap:
                windll.gdi32.DeleteDC(memDC)
                windll.user32.ReleaseDC(self.hwnd, hwndDC)
                return None
            oldBitmap = windll.gdi32.SelectObject(memDC, bitmap)
            result = windll.user32.PrintWindow(self.hwnd, memDC, self.PW_RENDERFULLCONTENT)
            if result:
                bmi = BITMAPINFO()
                bmi.bmiHeader.biSize = sizeof(BITMAPINFOHEADER)
                bmi.bmiHeader.biWidth = width
                bmi.bmiHeader.biHeight = -height
                bmi.bmiHeader.biPlanes = 1
                bmi.bmiHeader.biBitCount = 32
                bmi.bmiHeader.biCompression = 0
                buffer_size = width * height * 4
                buffer = create_string_buffer(buffer_size)
                windll.gdi32.GetDIBits(hwndDC, bitmap, 0, height, buffer, byref(bmi), 0)
                img = Image.frombuffer('RGBA', (width, height), buffer.raw, 'raw', 'BGRA', 0, 1)
                img = img.convert('RGB')
                windll.gdi32.SelectObject(memDC, oldBitmap)
                windll.gdi32.DeleteObject(bitmap)
                windll.gdi32.DeleteDC(memDC)
                windll.user32.ReleaseDC(self.hwnd, hwndDC)
                return img
            windll.gdi32.SelectObject(memDC, oldBitmap)
            windll.gdi32.DeleteObject(bitmap)
            windll.gdi32.DeleteDC(memDC)
            windll.user32.ReleaseDC(self.hwnd, hwndDC)
            return None
        except Exception:
            return None
    def _capture_with_bitblt(self, width, height):
        try:
            hwndDC = win32gui.GetWindowDC(self.hwnd)
            mfcDC = win32ui.CreateDCFromHandle(hwndDC)
            saveDC = mfcDC.CreateCompatibleDC()
            saveBitMap = win32ui.CreateBitmap()
            saveBitMap.CreateCompatibleBitmap(mfcDC, width, height)
            saveDC.SelectObject(saveBitMap)
            result = saveDC.BitBlt((0, 0), (width, height), mfcDC, (0, 0), win32con.SRCCOPY)
            if result is not None:
                bmpinfo = saveBitMap.GetInfo()
                bmpstr = saveBitMap.GetBitmapBits()
                if isinstance(bmpstr, tuple):
                    buffer = bytes(bmpstr)
                else:
                    buffer = bmpstr
                img = Image.frombuffer('RGB', (bmpinfo['bmWidth'], bmpinfo['bmHeight']), buffer, 'raw', 'BGRX', 0, 1)
                win32gui.DeleteObject(saveBitMap.GetHandle())
                saveDC.DeleteDC()
                mfcDC.DeleteDC()
                win32gui.ReleaseDC(self.hwnd, hwndDC)
                return img
            win32gui.DeleteObject(saveBitMap.GetHandle())
            saveDC.DeleteDC()
            mfcDC.DeleteDC()
            win32gui.ReleaseDC(self.hwnd, hwndDC)
            return None
        except Exception:
            return None
    def _capture_with_mss(self, left, top, width, height):
        try:
            sct = self._get_sct()
            monitor = {'left': left, 'top': top, 'width': width, 'height': height}
            screenshot = sct.grab(monitor)
            if screenshot is None:
                return None
            img = Image.frombytes('RGB', screenshot.size, screenshot.rgb)
            return img
        except Exception:
            return None
    def start_capture(self, hwnd, interval_ms, callback, output_dir=None):
        self.hwnd = hwnd
        self._stop_event.clear()
        def _capture_loop():
            capture_count = 0
            while not self._stop_event.is_set():
                try:
                    img = self.capture_window()
                    capture_count += 1
                    if callback:
                        callback({
                            'image': img,
                            'count': capture_count,
                            'hwnd': self.hwnd,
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
    def get_window_rect(self, hwnd=None):
        if hwnd:
            self.hwnd = hwnd
        if not self.hwnd:
            raise ValueError("窗口句柄未设置")
        left, top, right, bottom = win32gui.GetWindowRect(self.hwnd)
        return {
            'left': left,
            'top': top,
            'right': right,
            'bottom': bottom,
            'width': right - left,
            'height': bottom - top
        }
