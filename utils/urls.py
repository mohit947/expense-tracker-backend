from django.urls import path
from .views import ConvertCurrency

urlpatterns = [
    path("convert/", ConvertCurrency.as_view()),
]
