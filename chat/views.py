from django.shortcuts import render
from django.contrib.auth.models import User
from .models import Message


def home(request):
    return render(request, 'chat/home.html')


def room(request, room_name):

    users = User.objects.all()

    messages = Message.objects.filter(
        room__name=room_name
    )

    return render(
        request,
        'chat/room.html',
        {
            'room_name': room_name,
            'messages': messages,
            'users': users,
        }
    )