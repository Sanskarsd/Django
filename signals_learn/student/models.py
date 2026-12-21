from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)

class StudentProfile(models.Model):
    student = models.OneToOneField(
        Student,
        on_delete=models.CASCADE
    )
    bio = models.TextField(blank=True)