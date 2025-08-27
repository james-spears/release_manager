from django.contrib.auth.models import BaseUserManager, AbstractUser
from django.db import models
from django.db.models.signals import post_save, pre_delete  # new
from django.dispatch import receiver  # new
from django.conf import settings
from django.utils.translation import gettext_lazy as _
from django.urls import reverse
from django.contrib.auth.models import Permission
from django.core.management.utils import get_random_secret_key
from app.utils import unique_slugify
from app.models import SlugModel
from app.utils import snake_case


class UserManager(BaseUserManager):
    """Define a model manager for User model with no username field."""

    use_in_migrations = True

    def _create_user(self, email, password, **extra_fields):
        """Create and save a User with the given email and password."""
        if not email:
            raise ValueError('The given email must be set')
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_user(self, email, password=None, **extra_fields):
        """Create and save a regular User with the given email and password."""
        extra_fields.setdefault('is_staff', False)
        extra_fields.setdefault('is_superuser', False)
        return self._create_user(email, password, **extra_fields)

    def create_superuser(self, email, password, **extra_fields):
        """Create and save a SuperUser with the given email and password."""
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError(
                'Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError(
                'Superuser must have is_superuser=True.')

        return self._create_user(email, password, **extra_fields)


class User(AbstractUser):
    username = None
    email = models.EmailField(
        _("email address"), unique=True)
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []
    objects: UserManager = UserManager()


class Profile(SlugModel):  # new
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
    )
    # add additional fields for Profile

    first_name = models.CharField(max_length=100)

    last_name = models.CharField(max_length=100)

    def __str__(self):
        return f"Profile | {str(self.user)}"

    # class Meta:
    #     verbose_name = _("User Profile")
    #     verbose_name_plural = _("User Profiles")


@receiver(post_save, sender=User)  # new
def create_or_update_user_profile(sender, instance, created, **kwargs):
    Profile.objects.get_or_create(user=instance)
    Setting.objects.get_or_create(user=instance)
    Team.objects.get_or_create(user=instance)
    # TODO - Any pending invitations to teams should be handled here

    # TODO - Any tickets which belong to user email ?...

# @receiver(post_save, sender=Team)  # new
# def create_or_update_user_profile(sender, instance, created, **kwargs):
#     settings = Setting.objects.get_or_create(user=instance)
#     if settings.default_team is None:
#         settings.default_team = instance
#         settings.save()
#     if settings.current_team is None:
#         settings.current_team = instance
#         settings.save()


class Team(SlugModel):
    user = models.ForeignKey(settings.AUTH_USER_MODEL,
                             on_delete=models.CASCADE)

    name = models.CharField(max_length=200, default=_("My Team"))

    members = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name="teams", through="Member")

    slug = models.SlugField(unique=True)

    def save(self, *args, **kwargs):
        self.slug = self.slug or unique_slugify(
            self, self.name)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("team_detail", kwargs={'team_slug': self.slug})

    def __str__(self):
        return self.name


@receiver(post_save, sender=Team)  # new
def create_permissions(sender, instance, created, **kwargs):
    permissions = Permission.objects.all()
    for permission in permissions:
        Permission.objects.get_or_create(
            codename=f"{
                snake_case(
                    instance.slug)}.{
                permission.codename}",
            name=f"{
                instance.slug} | {
                permission.name}",
            content_type=permission.content_type)


@receiver(pre_delete, sender=Team)  # new
def clean_up_permissions(sender, instance, **kwargs):
    Permission.objects.filter(codename__contains=snake_case(instance.slug)).delete()


class Member(SlugModel):
    email = models.EmailField(_("Email Address"))

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True)

    team = models.ForeignKey(Team, on_delete=models.CASCADE)

    permissions = models.ManyToManyField(Permission)

    def get_event_permissions(self):
        return self.permissions.filter(codename__in=['add_event', 'change_event', 'delete_event', 'view_event'])

    code = models.CharField(default=get_random_secret_key, max_length=50, editable=False)

    slug = models.SlugField(unique=True)

    class State(models.TextChoices):
        PENDING = "P", _("Pending")
        ACCEPTED = "A", _("Accepted")
        SUSPENDED = "S", _("Suspended")

    state = models.CharField(
        max_length=1,
        choices=State,
        default=State.PENDING,
    )

    def save(self, *args, **kwargs):
        self.slug = self.slug or unique_slugify(
            self, self.email)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("member_detail", kwargs={'member_slug': self.slug, 'team_slug': self.team.slug})

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "team"], name="unique_user_team"
            )
        ]

    def __str__(self):
        return self.team.name


@receiver(post_save, sender=Member)  # new
def add_permissions_to_user(sender, instance, created, **kwargs):
    # TODO - handle case where user does not exist
    if instance.user:
        instance.user.user_permissions.clear()
        for permission in instance.permissions.all():
            instance.user.user_permissions.add(permission)


class Setting(SlugModel):  # new
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
    )
    # add additional fields for Profile

    default_team = models.OneToOneField(
        Team,
        on_delete=models.SET_NULL,
        related_name="default_team",
        null=True
    )

    current_team = models.OneToOneField(
        Team,
        on_delete=models.SET_NULL,
        related_name="current_team",
        null=True
    )

    def __str__(self):
        return f"Settings | {str(self.user)}"

    class Meta:
        verbose_name = _("Settings")
        verbose_name_plural = _("Settings")
