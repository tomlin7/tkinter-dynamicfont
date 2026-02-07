import os
import platform
import ctypes
from tkinter import font as tkfont

class FontLoader:
    def __init__(self):
        self.system = platform.system()
        self._loaded_fonts = []

        if self.system == "Linux":
            try:
                self.fontconfig = ctypes.CDLL("libfontconfig.so.1")
            except OSError:
                self.fontconfig = None

    def load(self, font_path: str) -> bool:
        """Loads a .ttf or .otf file into the application process."""
        if not os.path.exists(font_path):
            return False

        abs_path = os.path.abspath(font_path)

        if self.system == "Windows":
            # 0x10   FR_PRIVATE (process-specific)
            res = ctypes.windll.gdi32.AddFontResourceExW(abs_path, 0x10, 0)
            success = res > 0

        elif self.system == "Linux" and self.fontconfig:
            # add file to fontconfig's app-specific font set
            res = self.fontconfig.FcConfigAppFontAddFile(None, abs_path.encode('utf-8'))
            success = res != 0

        else:
            # macOS and other implementations often require
            # framework-specific calls (CoreText)
            success = False

        if success:
            self._loaded_fonts.append(abs_path)
        return success

    def list_families(self):
        """Returns a list of all available font families to Tkinter."""
        return tkfont.families()
