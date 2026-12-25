from django.contrib import admin
from rooms.models import Category, Room, Booking
# Register your models here.
admin.site.register(Category)
admin.site.register(Room)
admin.site.register(Booking)