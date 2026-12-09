"""Left navigation bar shown after login."""
import customtkinter as ctk

from momento import config as C
from momento.widgets.common import font, label

# Screens that work now
ITEMS = [("home", "Home")]
# Planned screens, shown greyed out
COMING_SOON = ["Timeline", "Albums", "Search", "Favorites", "Settings"]


class Sidebar(ctk.CTkFrame):
    def __init__(self, master, app):
        super().__init__(master, width=210, corner_radius=0, fg_color=C.CARD, border_width=0)
        self.app = app
        self.pack_propagate(False)
        label(self, "Momento", size=24, weight="bold", color=C.ROSE).pack(fill="x", padx=22, pady=(22, 18))
        self.buttons = {}
        for key, text in ITEMS:
            btn = ctk.CTkButton(self, text=text, anchor="w", height=38, corner_radius=8, font=font(13, "bold"),
                                fg_color="transparent", hover_color=C.GHOST_HOVER, text_color=C.TEXT,
                                command=lambda k=key: self.navigate(k))
            btn.pack(fill="x", padx=12, pady=2)
            self.buttons[key] = btn
        for text in COMING_SOON:
            row = ctk.CTkFrame(self, fg_color="transparent", height=38)
            row.pack(fill="x", padx=12, pady=2)
            label(row, text, size=13, weight="bold", color=C.INPUT_BORDER).pack(side="left", padx=(12, 0), pady=8)
            label(row, "Coming soon", size=11, color=C.INPUT_BORDER).pack(side="right", padx=8)

        self.new_btn = ctk.CTkButton(self, text="+  New memory", height=38, corner_radius=8, font=font(13, "bold"),
                                     fg_color=C.ROSE_TINT, hover_color=C.ROSE_TINT_HOVER, text_color=C.ROSE,
                                     command=lambda: self.app.show_view("form", root=True, nav="form"))
        self.new_btn.pack(fill="x", padx=12, pady=(14, 0))

        user_box = ctk.CTkFrame(self, fg_color="transparent")
        user_box.pack(side="bottom", fill="x", padx=12, pady=16)
        self.avatar = ctk.CTkLabel(user_box, text="", width=36, height=36, corner_radius=18,
                                   fg_color=C.SKY_BTN, text_color="#FFFFFF", font=font(13, "bold"))
        self.avatar.pack(side="left")
        info = ctk.CTkFrame(user_box, fg_color="transparent")
        info.pack(side="left", fill="x", expand=True, padx=(10, 0))
        self.name_label = label(info, "", size=13, weight="bold")
        self.name_label.pack(fill="x")
        ctk.CTkButton(info, text="Log out", anchor="w", width=0, height=20, fg_color="transparent",
                      hover_color=C.GHOST_HOVER, text_color=C.MUTED, font=font(12),
                      command=self.app.logout).pack(fill="x")

    def navigate(self, key):
        self.app.show_view(key, root=True)

    def set_active(self, key):
        for name, btn in self.buttons.items():
            if name == key:
                btn.configure(fg_color=C.ROSE, hover_color=C.ROSE_HOVER, text_color="#FFFFFF")
            else:
                btn.configure(fg_color="transparent", hover_color=C.GHOST_HOVER, text_color=C.TEXT)

    def set_user(self, user):
        self.avatar.configure(text=user.initials)
        name = user.full_name or user.username
        self.name_label.configure(text=name if len(name) <= 18 else name[:17] + "…")
