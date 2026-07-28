from django.urls import path

from .views import auth_login, auth_logout, register

urlpatterns = [
    path("login", auth_login, name="login"),
    path("register", register, name="register"),
    path("logout", auth_logout, name="logout"),
]
