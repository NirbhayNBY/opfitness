from django.db import models

class Course(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    duration = models.CharField(max_length=50)
    price = models.IntegerField()
    image = models.ImageField(upload_to='courses/')

    def __str__(self):
        return self.title
