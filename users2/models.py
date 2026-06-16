from django.db import models
from django.contrib.auth.models import User

class CustomUser(User):
    photo = models.ImageField(upload_to='users/', null=True)
    phone_number = models.CharField(max_length=20, null=True)
    gender = models.CharField(max_length=10,default = 'm', null = True)

    def __str__(self):
        return self.username