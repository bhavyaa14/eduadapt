from django.shortcuts import render,redirect,get_object_or_404

from django.urls import reverse_lazy

from quizz_app.forms import *

from quizz_app.models import *

from user_app.models import *

from django.views.generic import View,CreateView,UpdateView,ListView

# Create your views here.

class QuestionCreateView(CreateView):

    model = Question

    form_class = QuizAdd

    template_name = "quizadd.html"

    success_url = reverse_lazy("list")

    def form_valid(self,form):

        obj = form.save(commit=False)

        obj.correct_answer = self.request.POST.get("correct_answer")

        obj.save()

        return super().form_valid(form)
      

class QuestionListsview(ListView):

    model = Question

    template_name = "quizlist.html"

    context_object_name = "questions"


class QuestionDeleteView(View):

    def get(self,request,**kwargs):

        question = get_object_or_404(Question,id = kwargs.get("pk"))

        question.delete()

        return redirect('list')
    
class QuestionUpdateView(UpdateView):

    model = Question

    form_class = QuizAdd

    template_name = "quizupdate.html"

    success_url = reverse_lazy('list')

    def form_valid(self,form):

        obj = form.save(commit=False)

        obj.correct_answer = self.request.POST.get("correct_answer")

        obj.save()

        return super().form_valid(form)
    
class AdminDashboardView(View):

    def get(self, request):

        if request.user.is_authenticated and request.user.is_superuser:

            return render(request, "admin_dashboard.html")

        return render(request, "message.html", {"message": "You do not have permission to access this page."})
    
class AdminProgressView(View):

    def get(self, request):

        if request.user.is_authenticated and request.user.is_superuser:

            progress = UserProgress.objects.select_related('user', 'question').all()

            return render(request, "admin_progress.html", {"progress": progress})
        
        return render(request, "message.html", {"message": "You do not have permission to view this page."})
