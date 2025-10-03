from django.urls import path
from .views import MovieListView

urlpatterns = [
    # Cuando alguien visite 'api/movies/', Django llamará a nuestra MovieListView.
    path('movies/', MovieListView.as_view(), name='movie-list'),
]
