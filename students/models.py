from django.core.validators import MinValueValidator, RegexValidator
from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=120)
    roll_number = models.CharField(max_length=30, unique=True)
    email = models.EmailField()
    department = models.CharField(max_length=100)
    year = models.PositiveSmallIntegerField(validators=[MinValueValidator(1)])
    phone_number = models.CharField(
        max_length=20,
        validators=[
            RegexValidator(
                regex=r'^[6-9]\d{9}$',
                message='Enter a valid 10-digit Indian mobile number starting with 6, 7, 8, or 9.',
            )
        ],
    )

    class Meta:
        ordering = ['name', 'roll_number']

    def __str__(self):
        return f'{self.name} ({self.roll_number})'
