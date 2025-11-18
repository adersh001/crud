from django.db import models
from cloudinary.models import CloudinaryField

class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    photo = CloudinaryField('image', folder="students", blank=True, null=True)

    def __str__(self):
        return self.name
