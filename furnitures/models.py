from django.db import models

# Create your models here.

class Furniture(models.Model):
    name = models.CharField(max_length=100)
    material = models.CharField(max_length=100)
    color = models.CharField(max_length=50)
    price = models.PositiveIntegerField()
    photo = models.ImageField(upload_to='furnitures/',
                              default='furnitures/default.jpg')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)



    def __str__(self):
        return self.name