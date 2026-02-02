from django.urls import path
from .views import CategorySummary

urlpatterns = [
    path("category-summary/", CategorySummary.as_view()),
]
