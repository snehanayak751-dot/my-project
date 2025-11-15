from django.db import models

# Create your models here.
class animals(models.Model):
    animal_name = models.CharField(max_length=40)
    age = models.IntegerField()
    food = models.CharField(max_length=30)
    place = models.CharField(max_length=10)
class donar(models.Model):
    animal_name = models.CharField(max_length=40)
    donar_name = models.CharField(max_length=40)
    age = models.IntegerField()
    amount=models.IntegerField()
class caretaker(models.Model):
    name = models.CharField(max_length=40)
    experience= models.IntegerField()
    animal = models.CharField(max_length=20)
    salary=models.IntegerField()
