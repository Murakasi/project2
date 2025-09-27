from django.urls import path
from book import views

app_name = "book"
urlpatterns = [
    path("", views.home, name="home"),
]
