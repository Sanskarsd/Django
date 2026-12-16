from django.forms import ModelForm
from .models import Feedback

class FeedbackForm(ModelForm):
    class Meta:
        model = Feedback
        fields = "__all__"

        labels = {
            "studid": "Your Id",
            "courseid": "Course Id",
            "rating": "Rating",
            "comments": "Your Comment",
        }