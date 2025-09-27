from django.shortcuts import render
from django.http import HttpRequest, HttpResponse
from book.models import Book
# Create your views here.

def home(request: HttpRequest):
    books = Book.objects.all().order_by("price")
    context = {
        "books": books
    }
    return render(request, "book/home.html", context)
    