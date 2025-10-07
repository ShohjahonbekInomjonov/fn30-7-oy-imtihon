from django.urls import path
from .views import BookAPIView, BookDetailAPIView, AuthorAPIView, AuthorDetailAPIView, GenreAPIView, GenreDetailAPIView, PublisherAPIView, PublisherDetailAPIView

urlpatterns = [
    path('books/', BookAPIView.as_view()),
    path('books/<int:pk>', BookDetailAPIView.as_view()),
    path('authors/', AuthorAPIView.as_view()),
    path('authors/<int:pk>', AuthorDetailAPIView.as_view()),
    path('genres/', GenreAPIView.as_view()),
    path('genres/<int:pk>', GenreDetailAPIView.as_view()),
    path('publishers/', PublisherAPIView.as_view()),
    path('publishers/<int:pk>', PublisherDetailAPIView.as_view()),
]