from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    course = models.CharField(max_length=100)
    year = models.IntegerField()
    image = models.CharField(max_length=200)  # storing static image path

    def __str__(self):
        return self.name

# Create your models here.



class StudentRecord(models.Model):

    student_name = models.CharField(max_length=100)
    enrolled_subject = models.CharField(max_length=100)
    semester = models.IntegerField()
    section = models.CharField(max_length=10)
    academic_year = models.CharField(max_length=20)

    def __str__(self):
        return self.student_name


