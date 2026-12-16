from django.shortcuts import render
from django.views import View
from django.views.generic import ListView, DetailView, FormView
from .forms import FeedbackForm
from django.urls import reverse_lazy
from .models import Feedback, Course

from django.shortcuts import get_object_or_404

# Create your views here.

def index(request):
    return render(request,"studfeedback/index.html")


class Input(FormView):

    template_name="studfeedback/input.html"
    form_class=FeedbackForm
    success_url = reverse_lazy('feedback:index')

    def form_valid(self, form):
        form.save()
        return super().form_valid(form)

class ListFeedback(ListView):
    template_name="studfeedback/list_feedback.html"
    model=Course
    context_object_name="courses"


def CourseFeedback(request, pk):
    course = get_object_or_404(Course, pk=pk)
    feedback = Feedback.objects.filter(courseid=course)

    return render(request, "studfeedback/single_feedback.html", {
        "course": course,
        "feedback": feedback
    })