"""Small rounded label for a memory's mood."""
import customtkinter as ctk

from momento import config as C
from momento.widgets.common import font


class Chip(ctk.CTkLabel):
    def __init__(self, master, text, colors):
        bg, fg = colors
        super().__init__(master, text=f"  {text}  ", fg_color=bg, text_color=fg, corner_radius=10,
                         height=22, font=font(11, "bold"))


class MoodChip(Chip):
    def __init__(self, master, mood):
        super().__init__(master, mood, C.MOODS.get(mood, C.TAG_COLORS))
