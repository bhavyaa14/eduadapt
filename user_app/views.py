from django.shortcuts import render,redirect,get_object_or_404

# Create your views here.

from django.views.generic import View

from user_app.forms import UserregisterForm,Forgotemailform,Otpverifyform,Resetpasswordform

from user_app.models import *

from django.contrib.auth import authenticate,login,logout

from django.core.mail import send_mail

import random,time

from django.contrib.auth.hashers import make_password

from quizz_app.models import *

from django.db.models import Count, Q

class RegisterView(View):

    def get(self,request):

        form = UserregisterForm()

        return render(request,"signup.html",{"form":form})
    
    def post(self,request):

        form = UserregisterForm(request.POST)

        if form.is_valid():

            CustomUser.objects.create_user(username = form.cleaned_data.get("username"),
                                           mobile_number = form.cleaned_data.get("mobile_number"),
                                           email = form.cleaned_data.get("email"),
                                           password= form.cleaned_data.get("password") )
            
               
            
            return redirect("login")
        
        return render(request,"signup.html",{"form":form})

class LoginView(View):

    def get(self,request):

        return render(request,"login.html")
    
    def post(self,request):

        username = request.POST.get("username")

        password =  request.POST.get("password")

        user = authenticate(request, username = username , password = password)

        if user:

            login(request,user)

            return redirect("home")
        
        return render(request,"login.html")
    
class LogoutView(View):

    def get(self,request):

        logout(request)

        return redirect("login")
    

class ForgotpasswordView(View):

    def get (self,request):

        form = Forgotemailform

        return render(request,"forgot.html",{"form":form})
    
    def post (self,request):

        email = request.POST.get('email')

        user = CustomUser.objects.get(email = email)

        if user:

            otp_generate = random.randint(1000,9999)

            request.session['otp'] = otp_generate

            request.session['email'] = email

            send_mail (subject="forgot password",
                       message=str(otp_generate),
                       from_email="bhavyaprabhath14@gmail.com",
                       recipient_list=[email])
            
            print("done")

            return redirect("verify")
        
        form = Forgotemailform()

        return render(request,"forgot.html",{"form":form})
    

class OtpverifyView(View):

    def get(self,request):

        form = Otpverifyform()

        return render(request,"verify.html",{"form":form})
    
    def post(self,request):

        form = Otpverifyform(request.POST)

        otp = request.POST.get("otp")

        if request.session.get('otp') ==int(otp):

            return redirect("reset")

        return render(request,"verify.html",{"form":form})
    
class ResetpasswordView(View):

    def get(self,request):

        form = Resetpasswordform()

        return render(request,"reset.html",{"form":form})
    
    def post(self,request):

        new_password = request.POST.get("new_password")

        confirm_password = request.POST.get("confirm_password")

        if new_password != confirm_password:

            return render(request,"reset.html")
        
        email = request.session.get("email")

        user = CustomUser.objects.get(email = email)

        user.password = make_password(new_password)

        user.save()

        return redirect("login")
    
class BaseView(View):

    def get (self,request):

        return render(request,"home.html")
    

class QuizuserView(View):
    level_time = {"Easy": 10 * 60,
                  "Medium": 15 * 60,
                  "Hard": 20 * 60 }

    def get(self, request):

        level_up = request.session.pop("level_up", False)

        user_quiz, _ = UserQuiz.objects.get_or_create(user=request.user)

        current_level = user_quiz.current_level

        start_key = f"{current_level}_start_time"

        end_key = f"{current_level}_end_time"

        if end_key not in request.session:

            now = int(time.time())

            request.session[start_key] = now

            request.session[end_key] = now + self.level_time[current_level]

        time_left = request.session[end_key] - int(time.time())

        if time_left <= 0:

            request.session.pop(start_key, None)

            request.session.pop(end_key, None)

            return redirect("quiz_progress")

        attempted_ids = UserProgress.objects.filter(user=request.user,question__level=current_level).values_list("question_id", flat=True)

        question = Question.objects.filter(level=current_level).exclude(id__in=attempted_ids).order_by("id").first()

        if not question:

            return redirect("quiz_progress")

        total_questions = Question.objects.filter(level=current_level).count()

        return render(request, "quiz_user.html", {"question": question,
                                                  "time_left": time_left,
                                                  "current_level": current_level,
                                                  "level_up": level_up,
                                                  "question_number": attempted_ids.count() + 1,
                                                  "total_questions": total_questions,})

    def post(self, request):

        user_quiz = get_object_or_404(UserQuiz, user=request.user)

        current_level = user_quiz.current_level

        question = get_object_or_404(Question,id=request.POST.get("question_id"))

        selected_answer = request.POST.get("answer", "NoAnswer")

        is_correct = selected_answer == question.correct_answer

        start_key = f"{current_level}_start_time"
        
        end_key = f"{current_level}_end_time"

        now = int(time.time())

        start_time = request.session.get(start_key, now)
        
        time_taken = now - start_time  

        UserProgress.objects.create(user=request.user,
                                    question=question,
                                    selected_answer=selected_answer,
                                    is_correct=is_correct,
                                    time_taken=time_taken)

        time_left = request.session.get(end_key, now) - now

        if time_left <= 0:

            request.session.pop(start_key, None)

            request.session.pop(end_key, None)

            return redirect("quiz_progress")

        total_questions = Question.objects.filter(level=current_level).count()

        level_progress = UserProgress.objects.filter(user=request.user, question__level=current_level)

        attempted = level_progress.count()

        correct = level_progress.filter(is_correct=True).count()

        if attempted >= total_questions * 0.5 and correct >= attempted * 0.5:

            if current_level == "Easy":

                user_quiz.current_level = "Medium"

                request.session["level_up"] = True

            elif current_level == "Medium":

                user_quiz.current_level = "Hard"

                request.session["level_up"] = True

            request.session.pop(start_key, None)

            request.session.pop(end_key, None)

            user_quiz.save()

            return redirect("quiz_user")  

        return redirect("quiz_user")

class UserProgressView(View):

    def get(self, request):

        progress = UserProgress.objects.filter(user=request.user)

        total_attempted = progress.count()

        correct_answers = progress.filter(is_correct=True).count()

        wrong_answers = total_attempted - correct_answers

        level_data = []

        for level in ["Easy", "Medium", "Hard"]:

            level_qs = progress.filter(question__level=level)

            if level_qs.exists():

                attempted = level_qs.count()

                correct = level_qs.filter(is_correct=True).count()

                wrong = attempted - correct

                total_time = sum(q.time_taken for q in level_qs)

                minutes = total_time // 60

                seconds = total_time % 60

                level_data.append({"level": level,
                                   "attempted": attempted,
                                   "correct": correct,
                                   "wrong": wrong,
                                   "time_taken": f"{minutes:02d}:{seconds:02d}"})

        return render(request, "user_progress.html", {"total_attempted": total_attempted,
                                                      "correct_answers": correct_answers,
                                                      "wrong_answers": wrong_answers,
                                                      "level_data": level_data,})
