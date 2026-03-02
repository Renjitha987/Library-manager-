from django.shortcuts import render

from books.models import Book
from members.models import Member


def home_view(request):
    book_count = Book.objects.count()
    member_count = Member.objects.count()
    return render(request, 'index.html', {
        'book_count': book_count,
        'member_count': member_count,
        'nav': 'home'
    })
