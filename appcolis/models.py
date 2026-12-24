from django.utils import timezone
import random

from django.db import models

# Create your models here.
"""
status:
0: enregistré:
1: envoyé
2: livré

"""
class Parcel(models.Model):        
    description= models.CharField( max_length=100)
    address_dep = models.CharField(max_length=100)
    address_arr = models.CharField( max_length=100)
    weight = models.IntegerField()
    status = models.IntegerField(default=0)
    tracking_number = models.CharField(max_length=11, unique=True) # CM123456
    date = models.DateTimeField(default=timezone.now)

    def save(self, *args, **kwargs):                
        if not self.tracking_number:                    
            self.tracking_number = 'CM' + str(random.randint(111, 9999)  )              
            super().save()

    def __str__(self):
        return f"Colis N° {self.id} - {self.description} - {self.weight}g"