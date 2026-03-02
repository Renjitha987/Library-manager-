from django.db import models

class Member(models.Model):
    name = models.CharField(max_length=100)
    membership_id = models.CharField(max_length=20, unique=True)
    email = models.EmailField()
    active = models.BooleanField(default=True)

    def __str__(self):
        return self.name