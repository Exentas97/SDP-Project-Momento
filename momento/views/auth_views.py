"""Login and Register screens. Both inherit the brand panel from AuthView."""
import customtkinter as ctk

from momento import config as C
from momento.services import ValidationError
from momento.views.base_view import BaseView
from momento.widgets.art import make_scene
from momento.widgets.common import font, label, link_button, pil_image, primary_button
from momento.widgets.form_field import FormField, show_errors


class AuthView(BaseView):
    """Rose brand panel on the left, form card on the right."""

    def __init__(self, master, app):
        super().__init__(master, app)
        self.grid_columnconfigure((0, 1), weight=1, uniform="half")
        self.grid_rowconfigure(0, weight=1)
        self._build_brand()
        right = ctk.CTkFrame(self, fg_color=C.CARD, corner_radius=0)
        right.grid(row=0, column=1, sticky="nsew")
        self.form = ctk.CTkFrame(right, fg_color="transparent", width=360)
        self.form.place(relx=0.5, rely=0.5, anchor="center")

    def _build_brand(self):
        left = ctk.CTkFrame(self, fg_color=C.ROSE, corner_radius=0)
        left.grid(row=0, column=0, sticky="nsew")
        label(left, "Momento", size=44, weight="bold", color="#FFFFFF").place(x=44, y=44)
        label(left, "Keep every moment.", size=17, color="#FFE7EC").place(x=48, y=108)
        for i, (kind, caption, x, y) in enumerate([("beach", "Beach evening", 54, 190),
                                                    ("party", "Mum's birthday", 214, 300)]):
            frame = ctk.CTkFrame(left, fg_color="#FFFFFF", corner_radius=6)
            frame.place(x=x, y=y)
            img = pil_image(make_scene(kind, (360, 270)), (180, 135))
            ctk.CTkLabel(frame, text="", image=img).pack(padx=9, pady=(9, 2))
            ctk.CTkLabel(frame, text=caption, font=font(13, family=C.HAND_FONT),
                         text_color="#2D2D38").pack(anchor="w", padx=12, pady=(0, 8))

    def form_title(self, title, subtitle):
        label(self.form, title, size=26, weight="bold").pack(fill="x")
        label(self.form, subtitle, size=13, color=C.MUTED).pack(fill="x", pady=(0, 18))


class LoginView(AuthView):
    def __init__(self, master, app):
        super().__init__(master, app)
        self.form_title("Welcome back", "Log in to your memories")
        self.username = FormField(self.form, "Username")
        self.username.pack(fill="x")
        self.password = FormField(self.form, "Password", show="•")
        self.password.pack(fill="x", pady=(4, 0))
        self.show_pw = ctk.CTkCheckBox(self.form, text="Show password", font=font(12), text_color=C.TEXT,
                                       fg_color=C.ROSE, hover_color=C.ROSE_HOVER, border_color=C.INPUT_BORDER,
                                       checkbox_width=18, checkbox_height=18, command=self._toggle_show)
        self.show_pw.pack(anchor="w", pady=(2, 14))
        primary_button(self.form, "Log in", self.submit, width=360, height=40).pack(fill="x")
        row = ctk.CTkFrame(self.form, fg_color="transparent")
        row.pack(pady=(14, 0))
        label(row, "New here?", color=C.MUTED).pack(side="left")
        link_button(row, "Create an account", lambda: self.app.show_view("register")).pack(side="left")
        for field in (self.username, self.password):
            field.entry.bind("<Return>", lambda _e: self.submit())

    def _toggle_show(self):
        self.password.set_show("" if self.show_pw.get() else "•")

    def refresh(self, username="", **_):
        self.username.set(username)
        self.password.set("")
        show_errors({"username": self.username, "password": self.password}, {})
        (self.password if username else self.username).focus()

    def submit(self):
        try:
            user = self.core.auth.login(self.username.get(), self.password.get())
        except ValidationError as err:
            show_errors({"password": self.password}, err.errors)
            return
        self.app.login(user)


class RegisterView(AuthView):
    def __init__(self, master, app):
        super().__init__(master, app)
        self.form_title("Create your account", "Your memories stay on this computer")
        self.fields = {
            "full_name": FormField(self.form, "Full name"),
            "username": FormField(self.form, "Username", hint="3-20 letters, numbers or _"),
            "password": FormField(self.form, "Password", show="•", hint="At least 6 characters"),
            "confirm": FormField(self.form, "Confirm password", show="•"),
        }
        for field in self.fields.values():
            field.pack(fill="x", pady=(0, 2))
            field.entry.bind("<Return>", lambda _e: self.submit())
        primary_button(self.form, "Create account", self.submit, width=360, height=40).pack(fill="x", pady=(10, 0))
        row = ctk.CTkFrame(self.form, fg_color="transparent")
        row.pack(pady=(14, 0))
        label(row, "Already have an account?", color=C.MUTED).pack(side="left")
        link_button(row, "Log in", lambda: self.app.show_view("login")).pack(side="left")

    def refresh(self, **_):
        for field in self.fields.values():
            field.set("")
        show_errors(self.fields, {})
        self.fields["full_name"].focus()

    def submit(self):
        f = self.fields
        try:
            user = self.core.auth.register(f["full_name"].get(), f["username"].get(),
                                           f["password"].get(), f["confirm"].get())
        except ValidationError as err:
            show_errors(f, err.errors)
            return
        self.app.login(user)
