"""App-wide settings: file paths, colours, fonts and fixed choices."""
import sys
from pathlib import Path

# When packaged with PyInstaller, data lives next to Momento.exe
if getattr(sys, "frozen", False):
    BASE_DIR = Path(sys.executable).resolve().parent
    RESOURCE_DIR = Path(getattr(sys, "_MEIPASS", BASE_DIR))
else:
    BASE_DIR = Path(__file__).resolve().parent.parent
    RESOURCE_DIR = BASE_DIR

DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "momento.db"
SCHEMA_PATH = RESOURCE_DIR / "momento" / "database" / "schema.sql"

APP_NAME = "Momento"
APP_VERSION = "1.0"
WINDOW_SIZE = "1150x720"
MIN_SIZE = (960, 620)
if sys.platform.startswith("win"):
    FONT_FAMILY, HAND_FONT = "Segoe UI", "Segoe Print"
elif sys.platform == "darwin":
    FONT_FAMILY, HAND_FONT = "Helvetica Neue", "Chalkboard"
else:  # Linux: DejaVu Sans ships with most distributions; Tk falls back if missing
    FONT_FAMILY, HAND_FONT = "DejaVu Sans", "DejaVu Sans"

# Colours are (light mode, dark mode) pairs, as CustomTkinter expects
ROSE = ("#D43F58", "#E0566E")
ROSE_HOVER = ("#B8344B", "#C9485F")
ROSE_TINT = ("#FDECEF", "#3A1C24")
ROSE_TINT_HOVER = ("#F9D9DF", "#4A2430")
SKY = ("#2D6AA3", "#79AFE0")
SKY_BTN = ("#2D6AA3", "#3C78B0")
SKY_HOVER = ("#245A8B", "#326A9E")
BG = ("#F3F3F6", "#1C1C22")
CARD = ("#FFFFFF", "#26262E")
CARD_HOVER = ("#F7F7FA", "#2D2D36")
BORDER = ("#E3E3EA", "#34343E")
INPUT_BORDER = ("#D6D6DF", "#40404B")
TEXT = ("#1B1B22", "#ECECF1")
MUTED = ("#6A6A78", "#9A9AAB")
DANGER = ("#C0334B", "#F27088")
DANGER_BORDER = ("#F0C3CB", "#5A2A35")
GHOST = ("#FFFFFF", "#2B2B34")
GHOST_HOVER = ("#F0F0F4", "#34343E")
SUCCESS = ("#1D7A46", "#7FD3A3")

# mood -> ((chip background light, dark), (chip text light, dark))
MOODS = {
    "happy": (("#FDF3DC", "#3A2F14"), ("#8A5A00", "#F2C46A")),
    "calm": (("#E3F4EA", "#163223"), ("#1D7A46", "#7FD3A3")),
    "excited": (("#FDECEF", "#3A1C24"), ("#C0334B", "#F27088")),
    "nostalgic": (("#E8F1FA", "#182838"), ("#2D6AA3", "#79AFE0")),
    "sad": (("#ECEDF2", "#2E2F38"), ("#4A4C5C", "#C3C5D3")),
}
TAG_COLORS = (("#EEF0F4", "#33333D"), ("#3A3A48", "#D6D6E0"))

DATE_FORMAT = "%Y-%m-%d"
