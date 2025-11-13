from django.shortcuts import render,redirect
from django.http import HttpResponse
from .forms import PostForm
from .models import Post
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import permission_required

def home(request):
    form = PostForm()
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("posts")
    return render(request,"home.html",{"form":form})

@permission_required("core.change_post",raise_exception=True)
def edit_post(request,id):
    post = Post.objects.get(id = id)   
    context = {
        "post":post
    }
    return render(request, "edit_post.html",context )

from .decorators import group_required

@group_required("Editors")
def posts(request):
    print(request.user.groups.all())
    # if request.user.groups.filter(name = "Editors"):
    posts = Post.objects.all()
    return render(request,"posts.html",{"posts":posts})
    # else:
    #     return HttpResponse(f" You are not in group allowed to see this")


def login_view(request):
    if request.method =="POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        
        user = authenticate(request, username = username, password = password)
        print(user)
        if user is not None:
            login(request,user)
            return redirect("home")
        
    return render(request,"login.html")

def logout_view(request):
    logout(request)
    return redirect("login")