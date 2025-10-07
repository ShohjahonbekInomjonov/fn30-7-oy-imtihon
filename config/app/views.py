from rest_framework import generics, permissions
from rest_framework.permissions import BasePermission, SAFE_METHODS, IsAuthenticated, IsAdminUser
from rest_framework.throttling import UserRateThrottle
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import Author, Genre, Publisher, Book
from .serializer import AuthorSerializer, BookSerializer, GenreSerializer, PublisherSerializer
from .permissions import MyPermission
from .pagination import LargeResultsSetPagination, StandardResultsSetPagination


class BookAPIView(generics.ListCreateAPIView):
    queryset = Book.objects.order_by('-id')
    serializer_class = BookSerializer
    permission_classes = [permissions.DjangoModelPermissions]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['genre', 'publisher', 'author']
    search_fileds = ['title', 'annotation']
    ordering_fields = ['id', 'name', 'year']
    pagination_class = StandardResultsSetPagination

    def get_queryset(self):
        q = self.queryset.all()
        return q
    
    def get_serializer_class(self):
        if self.request.user.is_staff:
            s = BookSerializer
        else:
            s = self.serializer_class
        return s
    

class BookDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [IsAdminUser]
    pagination_class = LargeResultsSetPagination


class GenreAPIView(generics.ListCreateAPIView):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer
    permission_classes = [MyPermission]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ['name']
    ordering_fields = ['id', 'name']
    pagination_class = StandardResultsSetPagination

    def get_queryset(self):
        q = self.queryset.all()
        return q
    
    def get_serializer_class(self):
        if self.request.user.is_staff:
            s = GenreSerializer
        else:
            s = self.serializer_class
        return s


class GenreDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer
    permission_classes = [permissions.DjangoModelPermissions]
    pagination_class = LargeResultsSetPagination


class AuthorAPIView(generics.ListCreateAPIView):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer
    permission_classes = [MyPermission]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ['firstname', 'lastname', 'country']
    ordering_fields = ['id', 'firstname', 'lastname', 'birthday', 'country']
    pagination_class = StandardResultsSetPagination

    def get_queryset(self):
        q = self.queryset.all()
        return q

    def get_serializer_class(self):
        if self.request.user.is_staff:
            s = AuthorSerializer
        else:
            s = self.serializer_class
        return s
    

class AuthorDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer
    permission_classes = [IsAdminUser]
    pagination_class = LargeResultsSetPagination
    

class PublisherAPIView(generics.ListCreateAPIView):
    queryset = Publisher.objects.all()
    serializer_class = PublisherSerializer
    permission_classes = [MyPermission]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ['name']
    ordering_fields = ['id', 'name', 'created_to']
    pagination_class = StandardResultsSetPagination

    def get_queryset(self):
        q = self.queryset.all()
        return q

    def get_serializer_class(self):
        if self.request.user.is_staff:
            s = PublisherSerializer
        else:
            s = self.serializer_class
        return s
    

class PublisherDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Publisher.objects.all()
    serializer_class = PublisherSerializer
    permission_classes = [IsAdminUser]
    pagination_class = LargeResultsSetPagination