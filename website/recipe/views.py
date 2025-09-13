from django.shortcuts import render
from .models import Recipe
from django.db.models import Q

# Create your views here.
def index(request):
    recipes = Recipe.objects.all()
    recipe_search = request.GET.get('search', '')
    if recipe_search:
        recipes = recipes.filter(
            Q(name__icontains=recipe_search) | Q(type__icontains=recipe_search) | Q(difficulty__icontains=recipe_search)
        )
    return render(request, 'index.html', {'recipes': recipes, 'recipe_search': recipe_search})

def advanced(request):
    recipes = Recipe.objects.all()
    recipe_search = request.GET.get('search', '')
    recipe_filter = request.GET.get('filter', '')
    if recipe_search:
        recipes = recipes.filter(
            Q(name__icontains=recipe_search)
        )
    duration_filter = request.GET.get('duration', '')
    if duration_filter == '30_min_or_less':
        recipes = recipes.filter(time__lte=30)
    elif duration_filter == '30-60_min':
        recipes = recipes.filter(time__gte=30, time__lte=60)
    elif duration_filter == 'more_than_60_min':
        recipes = recipes.filter(time__gt=60)
    return render(request, 'advanced-search.html', {'recipes': recipes, 'recipe_search': recipe_search, 'duration_filter': duration_filter})
