from django.db import models
from django.contrib.auth.models import User
# Create your models here.

# Модель Категорія
class Category(models.Model):
    title = models.CharField(max_length=100)
# Модель Кімната
class Room(models.Model):
    number = models.IntegerField()
    description = models.TextField()
    price = models.FloatField()
    image = models.ImageField(upload_to='rooms_images', null=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True)
    capacity = models.IntegerField()

# Модель Бронювання
class Booking(models.Model):
    room = models.ForeignKey(Room, on_delete=models.SET_NULL, null=True, related_name="bookings")
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True,related_name="bookings")
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    creation_time = models.DateTimeField(auto_now_add=True)