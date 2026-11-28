from django.urls import path

from . import views

app_name="encyclopedia"
urlpatterns = [
    path("", views.index, name="index"),
    path("wiki/add", views.addEntry, name="add"),
    path("wiki/save", views.saveEditEntry, name="save"),
    path("wiki/random", views.getrandom, name="random"),

    path("wiki/<str:title>/edit", views.editEntry, name="edit"),
    path("wiki/<str:title>", views.title, name="title")
]
