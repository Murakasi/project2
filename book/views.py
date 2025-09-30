from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpRequest, HttpResponse, JsonResponse
from django.forms.models import model_to_dict
from book.models import Book
from decimal import Decimal 
import ex_1
# Create your views here.

def home(request: HttpRequest):
    books = Book.objects.all().order_by("-available", "price", "title")
    context = {
        "books": books
    }
    return render(request, "book/home.html", context)

def load_db(request:HttpRequest):
    file_path = ex_1.get_abspath("books_colection.json")
    data = ex_1.get_content_from_file(file_path)
    if not data:
        return HttpResponse("check you file")
    
    for book in data:
        title = book["title"]
        author = book["author"]
        price = Decimal(book['price'])
        available = book["available"] in [True, "True", "true", 1, "1"]

        Book.objects.get_or_create(
            title=title,
            defaults={
                "author": author,
                "price": price,
                "available": available
            }
        )
        
    return render(request, "book/Load_data.html")


def get_books(request:HttpRequest):
    books = Book.objects.all()
    book_list = [model_to_dict(book) for book in books]

    
    return JsonResponse(book_list, safe=False)


def get_book(request:HttpRequest, pk):
    book = get_object_or_404(Book, pk=pk)
    context = {
        "book": book,
    }
    return render(request, 'book/book.html', context)
    