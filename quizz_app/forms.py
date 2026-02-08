from django import forms

from quizz_app.models import *

class QuizAdd(forms.ModelForm):

    class Meta:

        model = Question

        exclude = ('',)  

       