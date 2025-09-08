from django.db import models

# Create your models here.
class CategoryModel(models.Model):
    name = models.CharField(blank=True, unique=True)
    
    def __str__(self):
        return self.name