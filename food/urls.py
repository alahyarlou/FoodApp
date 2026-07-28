from django.urls import path

from .views import *

urlpatterns = [
    path("", index, name="index"),
    path("detail/<int:id>", food_detail, name="food_detail"),
    path("menu", food_menu, name="food_menu"),
    path("category", category, name="category"),
    path("category/detail/<str:slug>", category_detail, name="category_detail"),
]
