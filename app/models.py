from django.db import models

from django.contrib.auth.models import User
#create your models here


class Profile(models.Model):
    username=models.OneToOneField(User,on_delete=models.CASCADE)
    address=models.CharField()
    email=models.EmailField()
    profileimg=models.ImageField(upload_to='pp')