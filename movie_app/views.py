from django.shortcuts import render, get_object_or_404
from .models import Movie
from django.db.models import Sum, Max, Min, Count, Avg, Value

# Create your views here.

def show_all_movie(request):
    movies = Movie.objects.all()
    agg = movies.aggregate(Avg('budget'), Avg('rating'), Min('rating'), Count('id'))
    
    data = {
        'movies' : movies,
        'agg' : agg
    }
    return render(request, 'movie_app/all_movies.html', context=data)

def show_one_movie(request, slug_movie):
    movie = get_object_or_404(Movie, slug=slug_movie)
    data = {
        'movie' : movie
    }
    return render(request, 'movie_app/one_movie.html', context=data)