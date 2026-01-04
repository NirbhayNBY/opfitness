from django.db import models

class Membership(models.Model):
    name = models.CharField(max_length=100)
    duration = models.CharField(max_length=50)
    price = models.IntegerField()
    features = models.TextField()

    def __str__(self):
        return self.name
