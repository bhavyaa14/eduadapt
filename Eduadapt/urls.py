"""
URL configuration for Eduadapt project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from user_app.views import *
from django.conf.urls.static import static
from django.conf import settings
from quizz_app.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('register/',RegisterView.as_view(),name="register"),
    path('login/',LoginView.as_view(),name="login"),
    path('logout/',LogoutView.as_view(),name="logout"),
    path('forgot/',ForgotpasswordView.as_view(),name="forgot"),
    path('verify/',OtpverifyView.as_view(),name="verify"),
    path('reset/',ResetpasswordView.as_view(),name="reset"),
    path('',BaseView.as_view(),name= "home"),
    path("admin_dashboard/", AdminDashboardView.as_view(), name="admin_dashboard"),
    path('addqstn/',QuestionCreateView.as_view(),name="add"),
    path('listqstn/',QuestionListsview.as_view(),name="list"),
    path('delqstn/<int:pk>',QuestionDeleteView.as_view(),name="del"),
    path('updateqstn/<int:pk>',QuestionUpdateView.as_view(),name="update"),
    path('adminprogress/',AdminProgressView.as_view(),name="admin_progress"),
    path('quiz/', QuizuserView.as_view(), name="quiz_user"),
    path("progress/", UserProgressView.as_view(), name="quiz_progress"),
  
]

urlpatterns += static(
    settings.MEDIA_URL,
    document_root=settings.MEDIA_ROOT
)