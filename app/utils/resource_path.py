import sys
import os

def get_resource_path(relative_path: str) -> str:
    """
    Get the absolute path to a resource.
    Works both in development (normal Python) and when frozen by PyInstaller.
    PyInstaller extracts files to sys._MEIPASS when running as .exe.
    """
    if getattr(sys, 'frozen', False):
        # Running as PyInstaller .exe
        base_path = sys._MEIPASS
    else:
        # Running as normal Python script from project root
        base_path = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    return os.path.join(base_path, relative_path)

def get_data_path(relative_path: str) -> str:
    """
    Get path for writable data (database, backups, exports).
    Always uses user's home directory.
    """
    if sys.platform == 'win32':
        base = os.path.join(os.environ.get('LOCALAPPDATA', os.path.expanduser('~')), 'SchoolSMS')
    else:
        base = os.path.join(os.path.expanduser('~'), '.school_sms')
    full_path = os.path.join(base, relative_path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    return full_path
