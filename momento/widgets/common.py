"""Shared building blocks so every screen looks the same."""
import customtkinter as ctk

from momento import config as C

_fonts = {}


def font(size=13, weight="normal", family=C.FONT_FAMILY):
    key = (size, weight, family)
    if key not in _fonts:
        _fonts[key] = ctk.CTkFont(family=family, size=size, weight=weight)
    return _fonts[key]


# ---------- buttons ----------
def _button(master, text, command, defaults, kw):
    opts = dict(corner_radius=8, height=36, font=font(13, "bold"))
    opts.update(defaults)
    opts.update(kw)
    return ctk.CTkButton(master, text=text, command=command, **opts)


def primary_button(master, text, command=None, **kw):
    return _button(master, text, command, dict(fg_color=C.ROSE, hover_color=C.ROSE_HOVER,
                                               text_color="#FFFFFF"), kw)


def ghost_button(master, text, command=None, **kw):
    return _button(master, text, command, dict(fg_color=C.GHOST, hover_color=C.GHOST_HOVER, text_color=C.TEXT,
                                               border_width=1, border_color=C.INPUT_BORDER), kw)


def link_button(master, text, command=None, **kw):
    return _button(master, text, command, dict(fg_color="transparent", hover_color=C.GHOST_HOVER,
                                               text_color=C.SKY, width=0, height=28, font=font(13, "bold")), kw)


# ---------- text, cards, inputs ----------
def label(master, text="", size=13, weight="normal", color=C.TEXT, **kw):
    opts = dict(anchor="w", justify="left")
    opts.update(kw)
    return ctk.CTkLabel(master, text=text, font=font(size, weight), text_color=color, **opts)


def card(master, **kw):
    opts = dict(fg_color=C.CARD, corner_radius=12, border_width=1, border_color=C.BORDER)
    opts.update(kw)
    return ctk.CTkFrame(master, **opts)


def entry(master, placeholder="", **kw):
    opts = dict(height=36, corner_radius=8, border_width=1, border_color=C.INPUT_BORDER,
                fg_color=C.CARD, text_color=C.TEXT, font=font(13))
    opts.update(kw)
    return ctk.CTkEntry(master, placeholder_text=placeholder, **opts)


def option_menu(master, values, command=None, **kw):
    opts = dict(height=36, corner_radius=8, fg_color=C.GHOST, button_color=C.GHOST_HOVER,
                button_hover_color=C.BORDER, text_color=C.TEXT, font=font(13), dropdown_font=font(13),
                dynamic_resizing=False)
    opts.update(kw)
    return ctk.CTkOptionMenu(master, values=values, command=command, **opts)


def clear(frame):
    for child in frame.winfo_children():
        child.destroy()


def bind_click(widget, callback):
    """Make a whole card clickable, including the labels inside it."""
    if isinstance(widget, ctk.CTkButton):
        return
    widget.bind("<Button-1>", lambda _e: callback())
    try:
        widget.configure(cursor="hand2")
    except Exception:  # some CTk widgets do not accept a cursor option
        pass
    for child in widget.winfo_children():
        bind_click(child, callback)


def pil_image(img, size):
    return ctk.CTkImage(light_image=img, dark_image=img, size=size)


def shorten(text, limit):
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"
