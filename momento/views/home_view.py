from datetime import datetime

import customtkinter as ctk

from momento import config as C
from momento.views.base_view import BaseView
from momento.widgets.common import clear, label, primary_button
from momento.widgets.memory_card import MemoryRow, empty_state


class HomeView(BaseView):
    def __init__(self, master, app):
        super().__init__(master, app)
        self.header = self.page_header(self, "")
        self.header.pack(fill="x", padx=30, pady=(24, 10))
        primary_button(self.header, "+  New memory", lambda: self.app.show_view("form")).pack(side="right")
        self.list = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.list.pack(fill="both", expand=True, padx=16, pady=(0, 10))

    def refresh(self, **_):
        self._title_label.configure(text=f"{_greeting()}, {self.user.first_name}")
        memories = self.core.memories.list_for_user(self.user.id)
        count = len(memories)
        self._subtitle_label.configure(text=f"You have kept {count} memor{'y' if count == 1 else 'ies'}."
                                       if count else "Welcome to Momento. Let's keep your first memory.")
        self._subtitle_label.pack(fill="x")
        clear(self.list)
        if not memories:
            empty_state(self.list, "No memories yet. Add your first one: a title, a date and a few words.",
                        "+  Add your first memory", lambda: self.app.show_view("form")).pack(fill="x", padx=14, pady=10)
            return
        label(self.list, "Your memories", size=16, weight="bold").pack(fill="x", padx=14, pady=(6, 6))
        for mem in memories:
            MemoryRow(self.list, mem, lambda m=mem: self.open_memory(m.id)).pack(fill="x", padx=14, pady=4)
        self.list._parent_canvas.yview_moveto(0)


def _greeting():
    hour = datetime.now().hour
    if hour < 12:
        return "Good morning"
    if hour < 17:
        return "Good afternoon"
    return "Good evening"
