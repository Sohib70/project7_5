from django.db import models

# Create your models here.

class Oquvmarkaz(models.Model):
    nomi = models.CharField(max_length=50)
    manzil = models.CharField(max_length=50)
    tel = models.CharField(max_length=20)

    def __str__(self):
        return self.nomi

