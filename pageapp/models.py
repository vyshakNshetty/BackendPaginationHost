from django.db import models

# Create your models here.
from django.db import models

class Review(models.Model):
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=150)
    location = models.CharField(max_length=100)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    headline = models.CharField(max_length=200)
    excerpt = models.TextField()
    # readMoreUrl = models.URLField(max_length=200, blank=True, null=True)
    date = models.DateField()
    rating = models.IntegerField(default=0)
    trek = models.CharField(max_length=150)

    def __str__(self):
        return f"{self.name} - {self.headline}"

  
