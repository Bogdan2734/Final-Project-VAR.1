from django.contrib.auth import (
    authenticate,
    login,
    logout,
    update_session_auth_hash,
)
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, redirect, render

from .forms import (
    LoginForm,
    ProfileEditForm,
    RegisterForm,
    UserPasswordChangeForm,
)
from .models import User


def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("users:login")
    else:
        form = RegisterForm()

    return render(request, "users/register.html", {"form": form})


def login_view(request):
    if request.method == "POST":
        form = LoginForm(request.POST)

        if form.is_valid():
            user = authenticate(
                request,
                username=form.cleaned_data["email"],
                password=form.cleaned_data["password"],
            )

            if user is not None:
                login(request, user)
                return redirect("projects:list")

            form.add_error(None, "Неверный email или пароль")
    else:
        form = LoginForm()

    return render(request, "users/login.html", {"form": form})


def logout_view(request):
    logout(request)
    return redirect("projects:list")


def user_list_view(request):
    users = User.objects.all().order_by("-id")
    active_filter = request.GET.get("filter")

    if request.user.is_authenticated:
        if active_filter == "owners-of-favorite-projects":
            users = User.objects.filter(
                owned_projects__in=request.user.favorites.all()
            ).distinct()

        elif active_filter == "owners-of-participating-projects":
            users = User.objects.filter(
                owned_projects__in=request.user.participated_projects.all()
            ).distinct()

        elif active_filter == "interested-in-my-projects":
            my_projects = request.user.owned_projects.all()
            users = User.objects.filter(
                favorites__in=my_projects
            ).distinct()

        elif active_filter == "participants-of-my-projects":
            my_projects = request.user.owned_projects.all()
            users = User.objects.filter(
                participated_projects__in=my_projects
            ).distinct()

    paginator = Paginator(users, 12)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    return render(request, "users/participants.html", {
        "participants": page_obj,
        "page_obj": page_obj,
        "active_filter": active_filter,
    })


def user_detail_view(request, user_id):
    profile_user = get_object_or_404(User, id=user_id)

    return render(
        request,
        "users/user-details.html",
        {
            "profile_user": profile_user,
            "participant": profile_user,
            "user_profile": profile_user,
            "user": profile_user,
        },
    )


@login_required
def profile_edit_view(request, user_id):
    profile_user = get_object_or_404(User, id=user_id)

    if request.user != profile_user and not request.user.is_staff:
        return redirect("users:detail", user_id=user_id)

    if request.method == "POST":
        form = ProfileEditForm(
            request.POST,
            request.FILES,
            instance=profile_user,
        )

        if form.is_valid():
            form.save()
            return redirect("users:detail", user_id=profile_user.id)
    else:
        form = ProfileEditForm(instance=profile_user)

    return render(
        request,
        "users/edit-profile.html",
        {
            "form": form,
            "profile_user": profile_user,
        },
    )


@login_required
def my_profile_edit_view(request):
    return profile_edit_view(request, request.user.id)


@login_required
def change_password_view(request, user_id):
    profile_user = get_object_or_404(User, id=user_id)

    if request.user != profile_user and not request.user.is_staff:
        return redirect("users:detail", user_id=user_id)

    if request.method == "POST":
        form = UserPasswordChangeForm(profile_user, request.POST)

        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            return redirect("users:detail", user_id=profile_user.id)
    else:
        form = UserPasswordChangeForm(profile_user)

    return render(
        request,
        "users/change-password.html",
        {
            "form": form,
            "profile_user": profile_user,
        },
    )


@login_required
def my_change_password_view(request):
    return change_password_view(request, request.user.id)