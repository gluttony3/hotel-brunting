from django.db import models
from django.contrib.auth.models import User
# Create your models here.

# Модель Категорія
class Category(models.Model):
    title = models.CharField(max_length=100)

    def __str__(self):
        return self.title
# Модель Кімната
class Room(models.Model):
    number = models.IntegerField()
    description = models.TextField()
    price = models.FloatField()
    image = models.ImageField(upload_to='rooms_images', null=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True)
    capacity = models.IntegerField()

    def __str__(self):
        return f"Room №{self.number} for {self.capacity} person(s)"

# Модель Бронювання
class Booking(models.Model):
    room = models.ForeignKey(Room, on_delete=models.SET_NULL, null=True, related_name="bookings")
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True,related_name="bookings")
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    creation_time = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.user.username} - {self.room} (з {self.start_time} по {self.end_time})"