from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

# Create your models here.

class Genre(models.Model):
    name = models.CharField(max_length=255, verbose_name="Jarn nomi")

    def __str__(self) -> str:
        return self.name


class Author(models.Model):
    firstname = models.CharField(max_length=255, verbose_name="Ismi")
    lastname = models.CharField(max_length=255, verbose_name="Familyasi")
    birthday = models.DateField(verbose_name="Tug'ilgan kuni")
    day_of_the_dead = models.DateField(null=True, blank=True, verbose_name="Vafot etgan kuni")
    country = models.CharField(max_length=255, verbose_name="Tug'ilgan davlati")

    def __str__(self) -> str:
        return f"{self.firstname} {self.lastname}"
    

class Publisher(models.Model):
    name = models.CharField(max_length=255, verbose_name="Nashriyotchi nomi")
    created_to = models.DateField(verbose_name="Tashkil topgan kuni")

    def __str__(self) -> str:
        return self.name


class Book(models.Model):
    title = models.CharField(max_length=255, verbose_name="Kitob nomi")
    annotation = models.TextField(max_length=500, verbose_name="Annotatsiyasi")
    year = models.IntegerField(validators=[MaxValueValidator(2026)], verbose_name="Bosib chiqarilgan yili")
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE, verbose_name="Jarni")
    author = models.ForeignKey(Author, on_delete=models.CASCADE, verbose_name="Muallifi")
    publisher = models.ForeignKey(Publisher, on_delete=models.CASCADE)

    def __str__(self) -> str:
        return self.title
