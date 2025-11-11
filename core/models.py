from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    pass 


class Post(models.Model):
    title = models.CharField(blank=True,null=True,max_length=50)
    
    
    
    def __str__(self):
        return f"{self.title}"