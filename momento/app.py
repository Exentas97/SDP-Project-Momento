"""The main window. It owns the services, the sidebar and all screens."""
import customtkinter as ctk

from momento import config as C
from momento.core import MomentoCore
from momento.views import PUBLIC_VIEWS, VIEWS
from momento.widgets.sidebar import Sidebar


class MomentoApp(ctk.CTk):
    def __init__(self, data_dir=C.DATA_DIR):
        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")
        super().__init__()
        self.title(C.APP_NAME)
        self.geometry(C.WINDOW_SIZE)
        self.minsize(*C.MIN_SIZE)
        self.configure(fg_color=C.BG)

        self.core = MomentoCore(data_dir)
        self.current_user = None
        self._history = []  # stack of (view name, kwargs) for the Back button

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.sidebar = Sidebar(self, self)
        self.content = ctk.CTkFrame(self, fg_color=C.BG, corner_radius=0)
        self.content.grid(row=0, column=1, sticky="nsew")
        self.content.grid_rowconfigure(0, weight=1)
        self.content.grid_columnconfigure(0, weight=1)

        self.views = {}
        for name, view_class in VIEWS.items():
            view = view_class(self.content, self)
            view.grid(row=0, column=0, sticky="nsew")
            self.views[name] = view

        self.protocol("WM_DELETE_WINDOW", self.on_close)
        self.show_view("login", root=True)

    # ---------- navigation ----------
    def show_view(self, name, root=False, replace=False, nav=None, **kwargs):
        """Open a screen. root=True starts a new history (sidebar clicks)."""
        if name not in PUBLIC_VIEWS and self.current_user is None:
            name, kwargs = "login", {}
        entry = (name, nav, kwargs)
        if root or not self._history:
            self._history = [entry]
        elif replace:
            self._history[-1] = entry
        else:
            self._history.append(entry)
        self._display(*entry)

    def go_back(self):
        """Return to the previous screen. Returns False if there is none."""
        if len(self._history) < 2:
            return False
        self._history.pop()
        self._display(*self._history[-1])
        return True

    def _display(self, name, nav, kwargs):
        if name in PUBLIC_VIEWS:
            self.sidebar.grid_remove()
        else:
            self.sidebar.grid(row=0, column=0, sticky="nsw")
            self.sidebar.set_active(nav or name)
        view = self.views[name]
        view.tkraise()
        view.refresh(**kwargs)

    # ---------- session ----------
    def login(self, user):
        self.current_user = user
        self.sidebar.set_user(user)
        self.show_view("home", root=True)

    def logout(self):
        self.current_user = None
        self.show_view("login", root=True)

    def on_close(self):
        self.core.close()
        self.destroy()
