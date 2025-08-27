from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import Permission
from .models import User, Profile, Team, Member
from .forms import CustomAuthenticationForm, CustomUserCreationForm

admin.site.register(Team)
admin.site.register(Member)

admin.site.login_form = CustomAuthenticationForm


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    form = CustomUserCreationForm
    list_display = ["email", "is_staff"]
    ordering = ["email"]

    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": (
                    "email",
                    "first_name",
                    "last_name",
                    "password1",
                    "password2",
                ),
            },
        ),
    )
    fieldsets = (
        (None, {"fields": ("email", "password")}),
        ("Personal info", {
         "fields": ("first_name", "last_name")}),
        (
            "Permissions",
            {
                "fields": (
                    "is_active",
                    "is_staff",
                    "is_superuser",
                    "groups",
                    "user_permissions",
                ),
            },
        ),
        ("Important dates", {
         "fields": ("last_login", "date_joined")}),
    )


admin.site.register(Profile)
admin.site.register(Permission)
# admin.site.register(Role)
# admin.site.register(User, UserAdmin)
