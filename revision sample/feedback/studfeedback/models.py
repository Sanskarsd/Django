from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

# Create your models here.

class Student(models.Model):
    roll=models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(1000)], unique=True)
    name=models.CharField(max_length=100)
    email=models.EmailField()
    dept=models.CharField(max_length=100)

    def __str__(self):
        return str(self.roll)

class Course(models.Model):
    code=models.CharField(max_length=15, unique=True)
    name=models.CharField(max_length=100)
    instructor=models.CharField(max_length=100)
    credits=models.PositiveIntegerField(validators=[MaxValueValidator(7)])
    def __str__(self):
            return str(self.code)

class Feedback(models.Model):
    studid=models.ForeignKey(Student, on_delete=models.CASCADE, related_name="feedbacks")
    courseid=models.ForeignKey(Course, on_delete=models.CASCADE, related_name="feedbacks")
    rating=models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    submitted_at=models.DateTimeField(auto_now_add=True)
    comments=models.CharField(max_length=200)

    class Meta:
        constraints=[
            models.UniqueConstraint(
                fields=["studid","courseid"],
                name="unique_student_course_feedback"
            )
        ]

