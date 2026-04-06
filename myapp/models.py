from django.db import models

# Create your models here.

class modelView(models.Model):
    name=models.CharField(max_length=80)
    age=models.IntegerField()
    hobbies=models.CharField(max_length=80)
    
