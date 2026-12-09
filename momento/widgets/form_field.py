"""A label + input + error message, used on every form."""
import customtkinter as ctk

from momento import config as C
from momento.widgets.common import entry, font, label


class FormField(ctk.CTkFrame):
    def __init__(self, master, title, placeholder="", show=None, hint=""):
        super().__init__(master, fg_color="transparent")
        label(self, title, size=12, weight="bold", color=C.MUTED).pack(fill="x")
        opts = {"show": show} if show else {}
        self.entry = entry(self, placeholder, **opts)
        self.entry.pack(fill="x", pady=(3, 0))
        self._hint = hint
        self.message = label(self, hint, size=11, color=C.MUTED, height=18)
        self.message.pack(fill="x")

    def get(self):
        return self.entry.get()

    def set(self, value):
        self.entry.delete(0, "end")
        if value:
            self.entry.insert(0, value)

    def set_error(self, text):
        self.message.configure(text=text, text_color=C.DANGER)
        self.entry.configure(border_color=C.DANGER)

    def clear_error(self):
        self.message.configure(text=self._hint, text_color=C.MUTED)
        self.entry.configure(border_color=C.INPUT_BORDER)

    def set_show(self, show):
        self.entry.configure(show=show)

    def focus(self):
        self.entry.focus_set()


def show_errors(fields, errors):
    """fields: {name: FormField}. Clears old errors and shows new ones."""
    for name, field in fields.items():
        if name in errors:
            field.set_error(errors[name])
        else:
            field.clear_error()


def section_title(master, text):
    return ctk.CTkLabel(master, text=text, font=font(15, "bold"), text_color=C.TEXT, anchor="w")
