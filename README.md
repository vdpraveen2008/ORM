# Ex02 Django ORM Web Application
## Date: 01/12/2026

## AIM
To develop a Django application to manage an online food delivery platform like Zomato/Swiggy using Object Relational Mapping (ORM).



## ENTITY RELATIONSHIP DIAGRAM



## DESIGN STEPS

### STEP 1:
Clone the problem from GitHub

### STEP 2:
Create a new app in Django project

### STEP 3:
Enter the code for admin.py and models.py

### STEP 4:
Execute Django admin and create details for 10 books

## PROGRAM
```
admin.py  

from django.contrib import admin
from .models import zomato,zomatoAdmin
admin.site.register(zomato,zomatoAdmin)

models.py

from django.db import models
from django.contrib import admin
class zomato(models.Model):
    ORDid=models.IntegerField()
    itemname=models.CharField(max_length=100)
    stock=models.IntegerField()
    price=models.IntegerField()
    rating=models.FloatField()

class zomatoAdmin(admin.ModelAdmin):
    list_display=('ORDid','itemname','stock','price','rating')
```

## OUTPUT

![alt text](<ormapp/Screenshot 2026-12-01 140159.png>)
## RESULT
Thus the program for creating E-commerce website database using ORM hass been executed successfully
