from django.db import models
from django.urls import reverse
from django.utils.text import slugify
from django.core.validators import MaxValueValidator, MinValueValidator
# Create your models here.

class Director(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    director_email= models.CharField()
    
    def __str__(self):                              
            return f"{self.first_name} {self.last_name}"


class DressingRoom(models.Model):
    floor = models.IntegerField()
    number = models.IntegerField()
    def __str__(self):
        return f"Floor - {self.floor}, number - {self.number}"
    
    
    
    
class Actor(models.Model):
    MALE = 'M'
    FEMALE = 'F'
    GENDERS = [
        (MALE, 'Male'),
        (FEMALE, 'Female')
    ]
    
    

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    gender= models.CharField(max_length=1, choices=GENDERS, default=MALE)
    dressing = models.OneToOneField(DressingRoom, on_delete=models.SET_NULL, null=True, blank=True)
    
    def __str__(self):
        if self.gender == self.MALE:                            
            return f"Actor {self.first_name} {self.last_name}"
        if self.gender == self.FEMALE:                            
                    return f"Actress {self.first_name} {self.last_name}"

class Movie(models.Model):
    EURO = 'EUR'
    USD = 'USD'
    UA = 'UA'
    
    
    CURRENCY_CHOICES = [
        (EURO, 'Euro'),
        (USD, 'Dollar'),
        (UA, 'Hrivnya')
    ]
    
    
    name = models.CharField(max_length=40)
    rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(100)])
    year = models.IntegerField(null=True, blank=True)
    budget = models.IntegerField(default=1000000, validators=[MinValueValidator(1)])
    currency = models.CharField(max_length=3, choices=CURRENCY_CHOICES, default=EURO)
    slug = models.SlugField(default='', null=False, db_index=True)
    director = models.ForeignKey(Director, on_delete=models.PROTECT, null=True)
    actors = models.ManyToManyField(Actor, null=True)
    
     
    
    def save(self, *args, **kwargs):
        self.slug = slugify(self.name)
        super(Movie, self).save(*args, **kwargs)
    
    def __str__(self):                              
        return f"{self.name} - {self.rating}%"
    
    def get_url(self):
        return reverse('movie-detail', args=[self.slug])
        
    
    

      
    
    
    
    
# Movie.objects.get(...=...)
# Movie.objects.filter(...(__gt/__lt/__gte/__lte/__isnull/__contains/__startswith/__endswith/__in(Needs brackets!))=... (, ...))
# Movie.objects.exclude(...=...)
# Movie.objects.create(name=..., rating= ..., ...) WITHOUT SAVE()

# from django.db.models import Q
# Movie.objects.filter(Q(...))
# example: Movie.objects.filter(Q(year__isnull=True), Q(rating=80))
# example: Movie.objects.filter(Q(year__isnull=True) &(=and/|(=or)) Q(rating=80))
# example: Movie.objects.filter(Q(year__isnull=True), ~Q(rating=80)) (~ =not)


