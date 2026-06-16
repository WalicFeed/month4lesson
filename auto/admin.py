from django.contrib import admin
from . import models

admin.site.register(models.Car)
admin.site.register(models.NumberCar)
admin.site.register(models.Review_car)
admin.site.register(models.Category)