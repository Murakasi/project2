from django.urls import path
from book import views

app_name = "book"
urlpatterns = [
    path("", views.home, name="home"),
    path("upload/", views.load_db, name="upload"),
    path("book/<int:pk>", views.get_book, name='book'),
    path("api/books/", views.get_books, name="books"),
]
