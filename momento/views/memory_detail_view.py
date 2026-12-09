"""One memory in full."""
import customtkinter as ctk

from momento import config as C
from momento.models import format_short
from momento.views.base_view import BaseView
from momento.widgets.common import card, clear, font, label, link_button
from momento.widgets.tag_chip import MoodChip


class MemoryDetailView(BaseView):
    def __init__(self, master, app):
        super().__init__(master, app)
        bar = ctk.CTkFrame(self, fg_color="transparent")
        bar.pack(fill="x", padx=30, pady=(20, 8))
        link_button(bar, "←  Back", self.back).pack(side="left")
        self.body = card(self)
        self.body.pack(fill="both", expand=True, padx=30, pady=(0, 24))
        self.memory = None

    def refresh(self, memory_id=None, **_):
        self.memory = self.core.memories.get(memory_id) if memory_id else None
        if not self.memory or self.memory.user_id != self.user.id:
            self.app.after(10, self.back)
            return
        self._render()

    def _render(self):
        clear(self.body)
        m = self.memory
        label(self.body, m.title, size=26, weight="bold", wraplength=800).pack(fill="x", padx=28, pady=(24, 2))
        meta = m.long_date + (f"  ·  {m.location}" if m.location else "")
        label(self.body, meta, size=13, color=C.MUTED).pack(fill="x", padx=28)
        if m.mood:
            MoodChip(self.body, m.mood).pack(anchor="w", padx=28, pady=(10, 0))
        story = ctk.CTkTextbox(self.body, wrap="word", fg_color=C.CARD, border_width=0, text_color=C.TEXT,
                               font=font(15))
        story.pack(fill="both", expand=True, padx=22, pady=(14, 0))
        story.insert("1.0", m.description or "No story written yet.")
        story.configure(state="disabled")
        if m.created_at:
            label(self.body, f"Added {format_short(m.created_at[:10])}", size=11, color=C.MUTED).pack(
                fill="x", padx=28, pady=(8, 18))

    def back(self):
        if not self.app.go_back():
            self.app.sidebar.navigate("home")
