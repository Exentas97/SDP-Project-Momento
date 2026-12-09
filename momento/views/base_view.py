"""Parent class of every screen (inheritance). Each screen overrides refresh() (polymorphism)."""
import customtkinter as ctk

from momento import config as C
from momento.widgets.common import label


class BaseView(ctk.CTkFrame):
    def __init__(self, master, app):
        super().__init__(master, fg_color=C.BG, corner_radius=0)
        self.app = app

    @property
    def user(self):
        return self.app.current_user

    @property
    def core(self):
        return self.app.core

    def refresh(self, **kwargs):
        """Reload this screen's data. Overridden by each screen."""

    def page_header(self, master, title, subtitle=""):
        """Title row used at the top of most screens. Returns the row so buttons can be added."""
        row = ctk.CTkFrame(master, fg_color="transparent")
        text = ctk.CTkFrame(row, fg_color="transparent")
        text.pack(side="left", fill="x", expand=True)
        self._title_label = label(text, title, size=24, weight="bold")
        self._title_label.pack(fill="x")
        self._subtitle_label = label(text, subtitle, size=13, color=C.MUTED)
        if subtitle:
            self._subtitle_label.pack(fill="x")
        return row

    def open_memory(self, memory_id):
        self.app.show_view("detail", memory_id=memory_id)
