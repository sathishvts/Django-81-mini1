from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from .models import Book

from bookstore.models import Book


def book_list(request):
    books = Book.objects.select_related('author').prefetch_related('categories')
    return render(request, 'bookstore/book_list.html', {'books': books})
