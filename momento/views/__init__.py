from momento.views.auth_views import LoginView, RegisterView
from momento.views.home_view import HomeView
from momento.views.memory_detail_view import MemoryDetailView
from momento.views.memory_form_view import MemoryFormView

# screen name -> class
VIEWS = {
    "login": LoginView,
    "register": RegisterView,
    "home": HomeView,
    "form": MemoryFormView,
    "detail": MemoryDetailView,
}
PUBLIC_VIEWS = ("login", "register")
