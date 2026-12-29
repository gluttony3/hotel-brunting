from django.urls import path
from rooms import views

urlpatterns = [
    path("", views.main_page, name="main_page"),
    path("room/<int:room_id>", views.room_detail, name="room-detail"),
]