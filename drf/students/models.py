from django.db import models

# Create your models here.
class Student(models.Model):
    name= models.CharField(max_length=100)
    roll= models.CharField(max_length=50)
    department= models.CharField(max_length=100)
