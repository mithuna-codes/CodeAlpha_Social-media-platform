from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.contrib.auth.models import User
from .models import Post, Comment, Follow, Profile

def feed(request):
    posts = Post.objects.select_related("author").prefetch_related("likes","comments").order_by("-created_at")
    return render(request, "network/feed.html", {"posts": posts})

@login_required
def create_post(request):
    if request.method == "POST":
        content = request.POST.get("content","").strip()
        if content:
            Post.objects.create(author=request.user, content=content)
            messages.success(request, "Your post has been published.")
        return redirect("feed")
    return redirect("feed")

@login_required
def add_comment(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == "POST":
        body = request.POST.get("body","").strip()
        if body:
            Comment.objects.create(post=post, author=request.user, body=body)
    return redirect("feed")

@login_required
def toggle_like(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if post.likes.filter(pk=request.user.pk).exists(): post.likes.remove(request.user)
    else: post.likes.add(request.user)
    return redirect("feed")

def profile(request, username):
    person = get_object_or_404(User, username=username)
    profile_obj, _ = Profile.objects.get_or_create(user=person)
    is_following = request.user.is_authenticated and Follow.objects.filter(follower=request.user, following=person).exists()
    return render(request, "network/profile.html", {
        "person": person, "profile_obj": profile_obj, "posts": person.posts.order_by("-created_at"),
        "followers": Follow.objects.filter(following=person).count(),
        "following": Follow.objects.filter(follower=person).count(), "is_following": is_following,
    })

@login_required
def edit_profile(request):
    profile_obj, _ = Profile.objects.get_or_create(user=request.user)
    if request.method == "POST":
        profile_obj.bio = request.POST.get("bio","")[:240]
        profile_obj.save()
        messages.success(request, "Profile updated.")
        return redirect("profile", username=request.user.username)
    return render(request, "network/edit_profile.html", {"profile_obj": profile_obj})

@login_required
def toggle_follow(request, username):
    person = get_object_or_404(User, username=username)
    if person != request.user:
        relation = Follow.objects.filter(follower=request.user, following=person)
        if relation.exists(): relation.delete()
        else: Follow.objects.create(follower=request.user, following=person)
    return redirect("profile", username=username)

def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            Profile.objects.get_or_create(user=user)
            login(request, user)
            return redirect("feed")
    else: form = UserCreationForm()
    return render(request, "registration/signup.html", {"form": form})
