from django.db import models
from django.contrib.auth.models import User


class Room(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Profile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    image = models.ImageField(
        upload_to='profiles/',
        default='default.jpg'
    )

    is_online = models.BooleanField(
        default=False
    )

    last_seen = models.DateTimeField(
        null=True,
        blank=True
    )

    def __str__(self):
        return self.user.username


class Message(models.Model):

    room = models.ForeignKey(
        Room,
        on_delete=models.CASCADE
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    content = models.TextField()

    attachment = models.FileField(
        upload_to='attachments/',
        blank=True,
        null=True
    )

    is_seen = models.BooleanField(
        default=False
    )

    timestamp = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.content
    attachment = models.ImageField(
    upload_to="chat_images/",
    blank=True,
    null=True
    )