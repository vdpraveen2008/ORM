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