from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    # Login and Logout
    path(
        "accounts/login/",
        auth_views.LoginView.as_view(
            template_name="registration/login.html"
        ),
        name="login",
    ),
    path(
        "accounts/logout/",
        auth_views.LogoutView.as_view(),
        name="logout",
    ),

    # Home Feed
    path("", views.feed, name="feed"),

    # Posts
    path("post/create/", views.create_post, name="create_post"),
    path("post/<int:pk>/comment/", views.add_comment, name="add_comment"),
    path("post/<int:pk>/like/", views.toggle_like, name="toggle_like"),

    # User Profiles
    path("profile/edit/", views.edit_profile, name="edit_profile"),
    path("profile/<str:username>/", views.profile, name="profile"),

    # Follow Users
    path("follow/<str:username>/", views.toggle_follow, name="toggle_follow"),

    # Signup
    path("signup/", views.signup, name="signup"),
]