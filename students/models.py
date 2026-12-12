from django.core.validators import MinValueValidator
from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=120)
    roll_number = models.CharField(max_length=30, unique=True)
    email = models.EmailField()
    department = models.CharField(max_length=100)
    year = models.PositiveSmallIntegerField(validators=[MinValueValidator(1)])
    phone_number = models.CharField(max_length=20)

    class Meta:
        ordering = ['name', 'roll_number']

    def __str__(self):
        return f'{self.name} ({self.roll_number})'
