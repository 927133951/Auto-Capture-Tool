import os
import sys
import json
_config_data = None
_config_path = None
def _get_config_path():
    global _config_path
    if _config_path is None:
        if getattr(sys, 'frozen', False):
            base_dir = os.path.dirname(sys.executable)
        else:
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        _config_path = os.path.join(base_dir, 'config.json')
    return _config_path
def _load_config():
    global _config_data
    if _config_data is None:
        config_path = _get_config_path()
        try:
            if os.path.exists(config_path):
                with open(config_path, 'r', encoding='utf-8') as f:
                    _config_data = json.load(f)
            else:
                _config_data = {
                    'video_output_dir': '',
                    'window_output_dir': '',
                    'screen_output_dir': '',
                    'video_interval': 1,
                    'window_interval': 1000,
                    'screen_interval': 1000
                }
        except Exception:
            _config_data = {
                'video_output_dir': '',
                'window_output_dir': '',
                'screen_output_dir': '',
                'video_interval': 1,
                'window_interval': 1000,
                'screen_interval': 1000
            }
    return _config_data
def _save_config():
    global _config_data
    if _config_data is not None:
        config_path = _get_config_path()
        try:
            with open(config_path, 'w', encoding='utf-8') as f:
                json.dump(_config_data, f, ensure_ascii=False, indent=2)
        except Exception:
            pass
def get(key, default=''):
    config = _load_config()
    return config.get(key, default)
def set(key, value):
    config = _load_config()
    config[key] = value
    _save_config()
def get_video_output_dir():
    return get('video_output_dir', '')
def set_video_output_dir(path):
    set('video_output_dir', path)
def get_window_output_dir():
    return get('window_output_dir', '')
def set_window_output_dir(path):
    set('window_output_dir', path)
def get_screen_output_dir():
    return get('screen_output_dir', '')
def set_screen_output_dir(path):
    set('screen_output_dir', path)
def get_video_interval():
    return get('video_interval', 1)
def set_video_interval(value):
    set('video_interval', value)
def get_window_interval():
    return get('window_interval', 1000)
def set_window_interval(value):
    set('window_interval', value)
def get_screen_interval():
    return get('screen_interval', 1000)
def set_screen_interval(value):
    set('screen_interval', value)
