from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=50)
    def __str__(self):
        return self.name

class Course(models.Model):
    course_id = models.CharField(max_length=10, unique=True)
    name = models.CharField(max_length=100)
    teacher = models.CharField(max_length=50)
    students = models.ManyToManyField(Student, through='Enrollment')
    def __str__(self):
        return self.name

class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    midterm_score = models.FloatField(default=0)
    final_score = models.FloatField(default=0)
    @property
    def average(self):
        return (self.midterm_score + self.final_score) / 2
