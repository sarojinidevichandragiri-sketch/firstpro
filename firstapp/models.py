from django.db import models

# Create your models here.

class relation(models.Model):
    name=models.CharField(max_length=30)
    age=models.IntegerField()
    work=models.CharField(max_length=30)
    relation=models.CharField(max_length=30)
