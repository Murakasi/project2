from django.db import models

# Create your models here.

class Book(models.Model):
    author = models.CharField(max_length=120)
    title = models.CharField(max_length=120, unique=True)
    price = models.DecimalField(max_digits=7, decimal_places=2)
    available = models.BooleanField()
    
    class Meta:
        db_table = 'books'
        
    def __str__(self):
        return self.title
    
    
    