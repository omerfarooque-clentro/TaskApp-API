from django.db import models #IGNORE
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    username = models.CharField(max_length=30, unique=True)
    password = models.CharField(max_length=100)


class Task(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True ,related_name='tasks')
    title = models.CharField(max_length=50)
    description = models.CharField(max_length=100) 
    created_at = models.DateTimeField(auto_now_add= True)
    is_complete = models.BooleanField(default=False)
  
   

