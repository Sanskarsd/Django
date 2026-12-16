from django.contrib import admin
from .models import Course, Student, Feedback
# Register your models here.

admin.site.register(Feedback)
admin.site.register(Student)
admin.site.register(Course)