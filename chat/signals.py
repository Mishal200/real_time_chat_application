from django.contrib.auth.signals import user_logged_in
from django.contrib.auth.signals import user_logged_out

from django.dispatch import receiver

from .models import Profile


@receiver(user_logged_in)
def online(sender, user, request, **kwargs):

    profile = Profile.objects.get(user=user)

    profile.is_online = True

    profile.save()


@receiver(user_logged_out)
def offline(sender, user, request, **kwargs):

    profile = Profile.objects.get(user=user)

    profile.is_online = False

    profile.save()