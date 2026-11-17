from django.urls import path

from .views import CapitalList


app_name = "capitals"

urlpatterns = [
    path('capitals/', CapitalList.as_view()),
]
