from django.contrib import admin

# Register your models here.
from quizz_app.models import *

from user_app.models import *

admin.site.register(CustomUser)

admin.site.register(Question)

admin.site.register(UserProgress)

