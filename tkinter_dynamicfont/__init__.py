from .manager import FontLoader

_loader = FontLoader()

def load_font(font_path):
    """Load a custom font file."""
    return _loader.load(font_path)

def get_families():
    """Check all currently available font families."""
    return _loader.list_families()
