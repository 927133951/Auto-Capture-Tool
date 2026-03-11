import cv2
import os
import threading
from modules.gpu_utils import GPUUtils
class VideoCapture:
    def __init__(self, video_path=None):
        self.video_path = video_path
        self.cap = None
        self.use_gpu = GPUUtils.is_gpu_available()
        self.fps = 0
        self.frame_count = 0
        self.width = 0
        self.height = 0
        self._stop_flag = False
        self._extract_thread = None
    def open_video(self, video_path):
        if self.cap is not None:
            self.cap.release()
        self.video_path = video_path
        self.cap = cv2.VideoCapture(video_path)
        if not self.cap.isOpened():
            raise ValueError(f"无法打开视频文件: {video_path}")
        self.fps = int(self.cap.get(cv2.CAP_PROP_FPS))
        self.frame_count = int(self.cap.get(cv2.CAP_PROP_FRAME_COUNT))
        self.width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        self.height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        return True
    def get_frame(self, frame_number):
        if self.cap is None or not self.cap.isOpened():
            raise ValueError("视频未打开")
        self.cap.set(cv2.CAP_PROP_POS_FRAMES, frame_number)
        ret, frame = self.cap.read()
        if not ret:
            return None
        if self.use_gpu:
            try:
                gpu_frame = cv2.cuda_GpuMat()
                gpu_frame.upload(frame)
                return gpu_frame.download()
            except:
                pass
        return frame
    def extract_frames(self, output_dir, interval=1, callback=None, image_format='PNG'):
        """
        异步提取视频帧到指定目录
        
        Args:
            output_dir: 输出目录
            interval: 提取间隔，默认为 1（提取每一帧）
            callback: 进度回调函数，接收包含进度信息的字典
            image_format: 图片格式，'PNG' 或 'JPEG'，默认为 'PNG'
        
        Returns:
            bool: 成功启动提取线程返回 True
        """
        self._stop_flag = False
        
        def _extract():
            result = self._extract_frames_core(
                output_dir=output_dir,
                interval=interval,
                callback=callback,
                image_format=image_format,
                stop_check_func=lambda: self._stop_flag
            )
            if callback:
                callback(result)
        
        self._extract_thread = threading.Thread(target=_extract, daemon=True)
        self._extract_thread.start()
        return True
    def extract_frames_sync(self, output_dir, interval=1, callback=None, image_format='PNG'):
        """
        同步提取视频帧到指定目录
        
        Args:
            output_dir: 输出目录
            interval: 提取间隔，默认为 1（提取每一帧）
            callback: 进度回调函数，接收包含进度信息的字典
            image_format: 图片格式，'PNG' 或 'JPEG'，默认为 'PNG'
        
        Returns:
            dict: 包含提取结果的字典 {'completed': True, 'total_extracted': count}
        """
        return self._extract_frames_core(
            output_dir=output_dir,
            interval=interval,
            callback=callback,
            image_format=image_format
        )
    
    def _extract_frames_core(self, output_dir, interval, callback, image_format, stop_check_func=None):
        """
        核心帧提取逻辑，可被同步和异步方法共享
        
        Args:
            output_dir: 输出目录
            interval: 提取间隔
            callback: 进度回调函数
            image_format: 图片格式（'PNG' 或 'JPEG'）
            stop_check_func: 可选的停止检查函数，返回 True 时停止提取
        
        Returns:
            dict: 包含提取结果的字典 {'completed': True, 'total_extracted': count}
        """
        if self.cap is None or not self.cap.isOpened():
            raise ValueError("视频未打开")
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        extracted_count = 0
        current_frame = 0
        
        while current_frame < self.frame_count:
            if stop_check_func and stop_check_func():
                break
                
            ret, frame = self.cap.read()
            if not ret:
                break
                
            if current_frame % interval == 0:
                ext = 'png' if image_format.upper() == 'PNG' else 'jpg'
                output_path = os.path.join(output_dir, f"frame_{extracted_count:06d}.{ext}")
                
                if image_format.upper() == 'PNG':
                    cv2.imwrite(output_path, frame, [cv2.IMWRITE_PNG_COMPRESSION, 3])
                else:
                    cv2.imwrite(output_path, frame, [cv2.IMWRITE_JPEG_QUALITY, 95])
                
                extracted_count += 1
                
                if callback:
                    progress = {
                        'current_frame': current_frame,
                        'total_frames': self.frame_count,
                        'extracted_count': extracted_count,
                        'progress_percent': round((current_frame / self.frame_count) * 100, 2),
                        'output_path': output_path
                    }
                    callback(progress)
            
            current_frame += 1
        
        return {'completed': True, 'total_extracted': extracted_count}
    
    def stop_extract(self):
        self._stop_flag = True
        if self._extract_thread and self._extract_thread.is_alive():
            self._extract_thread.join(timeout=2)
    def close(self):
        self._stop_flag = True
        if self.cap is not None:
            self.cap.release()
            self.cap = None
    def get_video_info(self):
        return {
            'video_path': self.video_path,
            'fps': self.fps,
            'frame_count': self.frame_count,
            'width': self.width,
            'height': self.height,
            'duration': self.frame_count / self.fps if self.fps > 0 else 0,
            'use_gpu': self.use_gpu
        }
    def __del__(self):
        self.close()
