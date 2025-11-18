from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User

@receiver(post_save, sender=User)
def post_user_created(sender, instance, created, **kwargs):
    if created:
        # Triggered ONLY when user is first created
        print("New user created:", instance.username)

        # Example: send welcome email
        # send_welcome_email(instance.email)

        # Example: create profile
        # Profile.objects.create(user=instance)

        # Example: add default settings
        # UserSettings.objects.create(user=instance)
