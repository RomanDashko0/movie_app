from django.contrib import admin
from .models import Movie, Director, Actor, DressingRoom
from django.db.models import QuerySet
# Register your models here.

class RatingFilter(admin.SimpleListFilter):
    title = 'Filter by rating'
    parameter_name = 'rating'
    
    def lookups(self, request, model_admin):
        return [
            ('<40', 'Low'),
            ('40-59', 'Average'),
            ('60-79', 'High'),
            ('80-100', 'Very High')
        ]
        
    def queryset(self, request, queryset: QuerySet):
        if self.value =='<40':
            return queryset.filter(rating__lt=40)
        elif self.value =='40-59':
            return queryset.filter(rating__gte=40, rating__lt=60)
        elif self.value =='<60-79':
            return queryset.filter(rating__gte=60, rating__lt=80)
        if self.value =='80-100':
            return queryset.filter(rating__gte=80)
        
    



@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ['name', 'rating', 'rating_status']
    list_editable = ['rating']
    ordering = ['rating', 'name']
    list_per_page = 5
    actions = ['set_dollars', 'set_euro']
    search_fields = ['name__istartswith', 'rating']
    list_filter = ['name', 'currency', RatingFilter]
    # fields = ['name', 'rating']
    
    exclude = ['slug']
    readonly_fields = ['name']
    
    filter_horizontal = ['actors']
    @admin.display(ordering='rating', description='Status')
    def rating_status(self, movie: Movie):
        if movie.rating < 50:
            return 'Why watch this?!'
        elif movie.rating < 70:
            return 'You can watch it once'
        elif movie.rating <= 85:
            return 'Pass'
        else:
            return 'Top'
        
    @admin.action(description='Set currency to dollars')
    def set_dollars(self, request, queryset: QuerySet):
        queryset.update(currency=Movie.USD)
        
    @admin.action(description='Set currency to euros')
    def set_euros(self, request, queryset: QuerySet):
        count_updated = queryset.update(currency=Movie.EURO)
        self.message_user(request,
                          f'{count_updated} records were updated')
        
        

@admin.register(Director)
class DirectorAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name']
    
@admin.register(Actor)
class ActorAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name']
    
@admin.register(DressingRoom)
class ActorAdmin(admin.ModelAdmin):
    list_display = ['floor', 'number']