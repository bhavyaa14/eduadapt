from django.db import models

from django.contrib import admin

from user_app.models import CustomUser

# Create your models here.

class Question(models.Model):

    question = models.TextField()

    option_a = models.CharField(max_length=100)

    option_b = models.CharField(max_length=100)

    option_c = models.CharField(max_length=100)

    option_d = models.CharField(max_length=100)

    correct_answer = models.CharField(max_length=50,choices = [('option_a','A'),
                                                         ('option_b','B'),
                                                         ('option_c','C'),
                                                         ('option_d','D')])

    level = models.CharField(max_length = 20, choices = [('Easy','Easy'),
                                                         ('Medium','Medium'),
                                                         ('Hard','Hard')])

class UserProgress(models.Model):

    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)

    question = models.ForeignKey(Question, on_delete=models.CASCADE)

    selected_answer = models.CharField(max_length=50)

    is_correct = models.BooleanField()

    time_taken = models.IntegerField(default=0)

    attempted_at = models.DateTimeField(auto_now_add=True)

