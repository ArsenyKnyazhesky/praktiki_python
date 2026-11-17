from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("form/<slug:slug>/", views.my_form, name="my_form"),
]
