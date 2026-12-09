"""Add a new memory."""
from datetime import date

import customtkinter as ctk

from momento import config as C
from momento.services import ValidationError
from momento.views.base_view import BaseView
from momento.widgets.common import card, font, ghost_button, label, option_menu, primary_button
from momento.widgets.form_field import FormField, show_errors

NO_MOOD = "No mood"


class MemoryFormView(BaseView):
    def __init__(self, master, app):
        super().__init__(master, app)
        top = self.page_header(self, "New memory")
        top.pack(fill="x", padx=30, pady=(24, 10))
        primary_button(top, "Save memory", self.save, width=130).pack(side="right")
        ghost_button(top, "Cancel", self.cancel, width=90).pack(side="right", padx=(0, 8))

        body = ctk.CTkScrollableFrame(self, fg_color="transparent")
        body.pack(fill="both", expand=True, padx=16, pady=(0, 10))
        form = card(body)
        form.pack(fill="x", padx=14, pady=4)
        form.grid_columnconfigure((0, 1, 2), weight=1, uniform="f")
        pad = dict(padx=10, sticky="ew")

        self.fields = {
            "title": FormField(form, "Title *", "What happened?"),
            "memory_date": FormField(form, "Date *", "YYYY-MM-DD", hint="Format: YYYY-MM-DD"),
            "location": FormField(form, "Location", "Where was it?"),
        }
        self.fields["title"].grid(row=0, column=0, columnspan=2, pady=(16, 0), **pad)
        self.fields["memory_date"].grid(row=0, column=2, pady=(16, 0), **pad)

        mood_box = ctk.CTkFrame(form, fg_color="transparent")
        mood_box.grid(row=1, column=0, **pad)
        label(mood_box, "Mood", size=12, weight="bold", color=C.MUTED).pack(fill="x")
        self.mood = option_menu(mood_box, [NO_MOOD] + [m.capitalize() for m in C.MOODS])
        self.mood.pack(fill="x", pady=(3, 18))
        self.fields["location"].grid(row=1, column=1, columnspan=2, **pad)

        story = ctk.CTkFrame(form, fg_color="transparent")
        story.grid(row=2, column=0, columnspan=3, **pad)
        label(story, "Story", size=12, weight="bold", color=C.MUTED).pack(fill="x")
        self.story = ctk.CTkTextbox(story, height=180, corner_radius=8, border_width=1, wrap="word",
                                    border_color=C.INPUT_BORDER, fg_color=C.CARD, text_color=C.TEXT, font=font(13))
        self.story.pack(fill="x", pady=(3, 12))

        self.form_error = label(form, "", size=12, color=C.DANGER)
        self.form_error.grid(row=3, column=0, columnspan=3, pady=(0, 16), **pad)

    def refresh(self, **_):
        self.fields["title"].set("")
        self.fields["memory_date"].set(date.today().isoformat())
        self.fields["location"].set("")
        self.mood.set(NO_MOOD)
        self.story.delete("1.0", "end")
        show_errors(self.fields, {})
        self.form_error.configure(text="")
        self.fields["title"].focus()

    def _data(self):
        mood = self.mood.get()
        return {
            "title": self.fields["title"].get(),
            "memory_date": self.fields["memory_date"].get(),
            "location": self.fields["location"].get(),
            "mood": None if mood == NO_MOOD else mood.lower(),
            "description": self.story.get("1.0", "end").strip(),
        }

    def save(self):
        try:
            memory_id = self.core.memory_service.create_memory(self.user.id, self._data())
        except ValidationError as err:
            show_errors(self.fields, err.errors)
            self.form_error.configure(text="Please fix the fields marked in red.")
            return
        self.app.show_view("detail", memory_id=memory_id, replace=True)

    def cancel(self):
        if not self.app.go_back():
            self.app.sidebar.navigate("home")
