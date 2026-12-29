from django.shortcuts import render
from rooms.models import Category, Room, Booking
# Функція представлення головної сторінки
def main_page(request):
    rooms = Room.objects.all()
    context = {
        "rooms": rooms
    }
    return render(request,template_name="main_page.html", context=context)
 # Функція представлення сторінки з деталями кімнат
def room_detail(request, room_id):
    room = Room.objects.get(id=room_id)
    context = {
        "room": room
    }
    return render(request, template_name="room_detail.html", context=context)