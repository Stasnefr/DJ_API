from django.db import models

class User(models.Model):
    email = models.CharField(max_length=100 ,unique=True)
    password = models.CharField(max_length=40)
    name =  models.CharField(max_length=50)
    is_active = models.BooleanField()
    created_at = models.DateTimeField()


class Workspaces(models.Model):    
    nema = models.CharField(max_length=50)
    owner_id = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField()


class    
