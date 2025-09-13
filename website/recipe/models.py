from django.db import models

# Create your models here.
class Recipe(models.Model):
    name = models.CharField(max_length=100)
    type = models.CharField(max_length=40)
    time = models.IntegerField()
    difficulty = models.CharField(max_length=40)
    ingredients = models.CharField(max_length=1000)