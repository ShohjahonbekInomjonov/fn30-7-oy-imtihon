from django.contrib import admin
from .models import Author, Book, Genre, Publisher

# Register your models here.

admin.site.register(Genre)
admin.site.register(Author)
admin.site.register(Publisher)
admin.site.register(Book)