from django.urls import path
from . import views

urlpatterns = [
    path("",views.home,name = "home"),
    path("posts/",views.posts,name = "posts"),
    path("edit-post/<int:id>",views.edit_post,name = "edit_post"),
    path("login/",views.login_view,name = "login"),
    path("logout/",views.logout_view,name = "logout"),
]