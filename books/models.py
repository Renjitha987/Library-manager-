from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=200)
    isbn = models.CharField(max_length=20, unique=True)
    author = models.CharField(max_length=100)
    available_copies = models.IntegerField()

    def __str__(self):
        return self.title