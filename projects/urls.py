from django.urls import path
from . import views

app_name = "projects"

urlpatterns = [
    path("", views.project_list_view, name="list"),
    path("projects/list", views.project_list_view, name="list_alias"),
    path("projects/list/", views.project_list_view, name="list_alias_slash"),

    path("projects/create-project/", views.project_create_view, name="create"),

    path("projects/favorites", views.favorite_projects_view, name="favorites_alias"),
    path("projects/favorites/", views.favorite_projects_view, name="favorites"),

    path("projects/<int:project_id>/", views.project_detail_view, name="detail"),
    path("projects/<int:project_id>/edit/", views.project_edit_view, name="edit"),

    path("projects/<int:project_id>/complete/", views.project_complete_view, name="complete"),

    path(
        "projects/<int:project_id>/toggle-participation/",
        views.toggle_participation_view,
        name="toggle_participation"
    ),
    path(
        "projects/<int:project_id>/toggle-participate/",
        views.toggle_participation_view,
        name="toggle_participate"
    ),

    path(
        "projects/<int:project_id>/toggle-favorite/",
        views.toggle_favorite_view,
        name="toggle_favorite"
    ),
]