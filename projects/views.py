from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.shortcuts import render, redirect, get_object_or_404

from .forms import ProjectForm
from .models import Project

from django.http import JsonResponse


def project_list_view(request):
    projects = Project.objects.all().select_related("owner").order_by("-created_at")
    paginator = Paginator(projects, 12)
    page_obj = paginator.get_page(request.GET.get("page"))

    return render(request, "projects/project-list.html", {
        "projects": page_obj,
        "page_obj": page_obj,
    })


def project_detail_view(request, project_id):
    project = get_object_or_404(Project.objects.select_related("owner"), id=project_id)

    return render(request, "projects/project-detail.html", {
        "project": project,
    })


@login_required
def project_create_view(request):
    if request.method == "POST":
        form = ProjectForm(request.POST)
        if form.is_valid():
            project = form.save(commit=False)
            project.owner = request.user
            project.save()
            return redirect("projects:detail", project_id=project.id)
    else:
        form = ProjectForm()

    return render(request, "projects/create-project.html", {
        "form": form,
        "is_edit": False,
    })


@login_required
def project_edit_view(request, project_id):
    project = get_object_or_404(Project, id=project_id)

    if request.user != project.owner and not request.user.is_staff:
        return redirect("projects:detail", project_id=project.id)

    if request.method == "POST":
        form = ProjectForm(request.POST, instance=project)
        if form.is_valid():
            form.save()
            return redirect("projects:detail", project_id=project.id)
    else:
        form = ProjectForm(instance=project)

    return render(request, "projects/create-project.html", {
        "form": form,
        "is_edit": True,
    })


@login_required
def project_complete_view(request, project_id):
    project = get_object_or_404(Project, id=project_id)

    if request.user != project.owner and not request.user.is_staff:
        if request.method == "POST":
            return JsonResponse({"status": "error"}, status=403)

        return redirect("projects:detail", project_id=project.id)

    project.status = Project.STATUS_CLOSED
    project.save()

    if request.method == "POST":
        return JsonResponse({"status": "ok"})

    return redirect("projects:detail", project_id=project.id)


@login_required
def toggle_participation_view(request, project_id):
    project = get_object_or_404(Project, id=project_id)

    if request.user in project.participants.all():
        project.participants.remove(request.user)
        participant = False
    else:
        project.participants.add(request.user)
        participant = True

    if request.method == "POST":
        return JsonResponse({
            "status": "ok",
            "participant": participant,
        })

    return redirect("projects:detail", project_id=project.id)


@login_required
def toggle_favorite_view(request, project_id):
    project = get_object_or_404(Project, id=project_id)

    if project in request.user.favorites.all():
        request.user.favorites.remove(project)
        favorite = False
    else:
        request.user.favorites.add(project)
        favorite = True

    if request.method == "POST":
        return JsonResponse({
            "status": "ok",
            "favorite": favorite,
        })

    return redirect(request.META.get("HTTP_REFERER", "/"))


@login_required
def favorite_projects_view(request):
    projects = request.user.favorites.all().select_related("owner").order_by("-created_at")
    paginator = Paginator(projects, 12)
    page_obj = paginator.get_page(request.GET.get("page"))

    return render(request, "projects/favorite-projects.html", {
        "projects": page_obj,
        "page_obj": page_obj,
    })