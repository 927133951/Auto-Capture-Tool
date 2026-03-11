import cv2
import platform
class GPUUtils:
    @staticmethod
    def check_cuda_available():
        try:
            cuda_count = cv2.cuda.getCudaEnabledDeviceCount()
            return cuda_count > 0, cuda_count
        except:
            return False, 0
    @staticmethod
    def get_gpu_info():
        info = {
            'cuda_available': False,
            'cuda_device_count': 0,
            'opencv_cuda_support': False,
            'platform': platform.system(),
            'gpu_name': 'N/A'
        }
        try:
            cuda_available, cuda_count = GPUUtils.check_cuda_available()
            info['cuda_available'] = cuda_available
            info['cuda_device_count'] = cuda_count
            info['opencv_cuda_support'] = cuda_available
            if cuda_available and cuda_count > 0:
                pass
        except:
            pass
        return info
    @staticmethod
    def is_gpu_available():
        available, _ = GPUUtils.check_cuda_available()
        return available
    @staticmethod
    def get_device_preference():
        if GPUUtils.is_gpu_available():
            return 'GPU'
        return 'CPU'
