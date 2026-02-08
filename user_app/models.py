from django.db import models

# Create your models here.

from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):

    mobile_number = models.CharField(max_length=12, unique=True)

class UserQuiz(models.Model):

    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)

    current_level = models.CharField(max_length=10, choices=[('Easy','Easy'),
                                                             ('Medium','Medium'),
                                                             ('Hard','Hard')], default='Easy')
    
    easy_time_spent = models.IntegerField(default=0)

    medium_time_spent = models.IntegerField(default=0)

    hard_time_spent = models.IntegerField(default=0)
    
    level_start_time = models.DateTimeField(null=True, blank=True)
