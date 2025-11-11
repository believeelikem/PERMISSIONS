from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Post, CustomUser
from .forms import CustomUserCreationForm,CustomUserChangeForm


admin.site.register(Post)

class CustomUserAdmin(UserAdmin):
    add_form = CustomUserCreationForm
    form = CustomUserChangeForm
    
    model=CustomUser
    
admin.site.register(CustomUser, CustomUserAdmin)