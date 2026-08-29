from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('', views.show_all_movie),
    path('<slug:slug_movie>/', views.show_one_movie, name='movie-detail'),

]