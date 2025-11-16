from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=255, unique=True)
    roll_no = models.CharField(max_length=255, unique=True)
    course = models.CharField(max_length=255)
    batch = models.CharField(max_length=255)
    lacture = models.CharField(max_length=255)
    image = models.ImageField(upload_to="images/")

    def __str__(self):
        return self.name


class Attendance(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    time = models.TimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.name} → {self.date}"
