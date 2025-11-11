from django import forms
from .models import Post, CustomUser
from django.contrib.auth.forms import UserCreationForm, UserChangeForm, AdminUserCreationForm

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = "__all__" 

        
class CustomUserCreationForm(AdminUserCreationForm):
    class Meta((AdminUserCreationForm.Meta)):
        model = CustomUser
        fields = ['username']

        
class CustomUserChangeForm(UserChangeForm):
    class Meta((UserChangeForm.Meta)):
        model = CustomUser
        fields = ['username']

        
