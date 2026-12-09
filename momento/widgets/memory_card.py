"""A row that shows one memory in a list."""
import customtkinter as ctk

from momento import config as C
from momento.widgets.common import bind_click, card, label, primary_button, shorten
from momento.widgets.tag_chip import MoodChip


class MemoryRow(ctk.CTkFrame):
    def __init__(self, master, memory, on_click):
        super().__init__(master, fg_color=C.CARD, corner_radius=12, border_width=1, border_color=C.BORDER)
        self.grid_columnconfigure(0, weight=1)
        label(self, shorten(memory.title, 70), size=15, weight="bold").grid(
            row=0, column=0, sticky="ew", padx=16, pady=(12, 0))
        meta = memory.short_date + (f"  ·  {memory.location}" if memory.location else "")
        label(self, meta, size=12, color=C.MUTED).grid(row=1, column=0, sticky="ew", padx=16)
        preview = shorten(memory.description.replace("\n", " "), 110) if memory.description else ""
        label(self, preview, size=13, color=C.MUTED).grid(row=2, column=0, sticky="ew", padx=16, pady=(2, 12))
        if memory.mood:
            MoodChip(self, memory.mood).grid(row=0, column=1, rowspan=3, padx=16)
        bind_click(self, on_click)


def empty_state(master, text, button_text=None, command=None):
    box = card(master)
    label(box, text, size=14, color=C.MUTED, anchor="center", justify="center").pack(padx=24, pady=(28, 12))
    if button_text:
        primary_button(box, button_text, command).pack(pady=(0, 28))
    return box
