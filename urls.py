from django.conf import settings
from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver


class Task(models.Model):
    text = models.CharField(max_length=255)
    date = models.DateField()
    is_completed = models.BooleanField(default=False)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.CASCADE,
        related_name='tasks',
    )

    def __str__(self):
        return self.text


class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    email_verified = models.BooleanField(default=False)

    def __str__(self):
        return f"Profile({self.user.username})"


@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)


try:
    from allauth.account.signals import email_confirmed

    @receiver(email_confirmed)
    def handle_email_confirmed(request, email_address, **kwargs):
        user = email_address.user
        profile = getattr(user, 'profile', None)
        if profile:
            profile.email_verified = True
            profile.save()
except Exception:
    # allauth not installed / available in this environment
    pass
