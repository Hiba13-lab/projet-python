from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)

    def __str__(self):
        return self.name


class Bus(models.Model):
    number = models.CharField(max_length=20)
    capacity = models.IntegerField()

    def __str__(self):
        return self.number


class Trip(models.Model):
    from_location = models.CharField(max_length=100)
    to_location = models.CharField(max_length=100)
    time = models.TimeField()
    bus = models.ForeignKey(Bus, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.from_location} → {self.to_location}"


 
class Reservation(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    trip = models.ForeignKey(Trip, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.student} -> {self.trip}"