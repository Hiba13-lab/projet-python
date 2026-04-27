from django.contrib import admin
from .models import Student, Bus, Trip, Reservation
@admin.register(Bus)
class BusAdmin(admin.ModelAdmin):
    list_display = ('number', 'capacity')   
    search_fields = ('number',)           
    list_filter = ('capacity',)          
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone')
    search_fields = ('name', 'phone')
@admin.register(Trip)
class TripAdmin(admin.ModelAdmin):
    list_display = ('from_location', 'to_location', 'time', 'bus')
    list_filter = ('bus',)       
@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ('student', 'trip', 'date')
    list_filter = ('date',)    