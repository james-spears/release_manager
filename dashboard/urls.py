from django.urls import path, include

from . import views

urlpatterns = [
    # Dashboard
    path("home", views.DashboardView.as_view(), name="dashboard"),
    # Releases
    path("releases", views.ReleaseListView.as_view(), name="release_list"),
    path("releases/create", views.ReleaseCreateView.as_view(),
         name="release_create"),
    path("releases/<slug:release_slug>", views.ReleaseDetailView.as_view(),
         name="release_detail"),
    path("releases/<slug:release_slug>/update",
         views.ReleaseUpdateView.as_view(), name="release_update"),
    # Gate
    path("gates", views.GateListView.as_view(), name="gate_list"),
    path("gates/create", views.GateCreateView.as_view(),
         name="gate_create"),
    path("gates/<slug:gate_slug>", views.GateDetailView.as_view(),
         name="gate_detail"),
    path("gates/<slug:gate_slug>/update",
         views.GateUpdateView.as_view(), name="gate_update"),
    # Conditions
    path("conditions", views.ConditionListView.as_view(), name="condition_list"),
    path("conditions/create", views.ConditionCreateView.as_view(),
         name="condition_create"),
    path("conditions/<slug:condition_slug>", views.ConditionDetailView.as_view(),
         name="condition_detail"),
    path("conditions/<slug:condition_slug>/update",
         views.ConditionUpdateView.as_view(), name="condition_update"),
    # Project
    path("projects", views.ProjectListView.as_view(), name="project_list"),
    path("projects/create", views.ProjectCreateView.as_view(),
         name="project_create"),
    path("projects/<slug:project_slug>", views.ProjectDetailView.as_view(),
         name="project_detail"),
    path("projects/<slug:project_slug>/update",
         views.ProjectUpdateView.as_view(), name="project_update"),
    # Asset
    path("assets", views.AssetListView.as_view(), name="asset_list"),
    path("assets/create", views.AssetCreateView.as_view(),
         name="asset_create"),
    path("assets/<slug:asset_slug>", views.AssetDetailView.as_view(),
         name="asset_detail"),
    path("assets/<slug:asset_slug>/update",
         views.AssetUpdateView.as_view(), name="asset_update"),
    # Artifact
    path("artifacts", views.ArtifactListView.as_view(), name="artifact_list"),
    path("artifacts/create", views.ArtifactCreateView.as_view(),
         name="artifact_create"),
    path("artifacts/<slug:artifact_slug>", views.ArtifactDetailView.as_view(),
         name="artifact_detail"),
    path("artifacts/<slug:artifact_slug>/update",
         views.ArtifactUpdateView.as_view(), name="artifact_update"),
    # Inspection
    path("inspections", views.InspectionListView.as_view(), name="inspection_list"),
    path("inspections/create", views.InspectionCreateView.as_view(),
         name="inspection_create"),
    path("inspections/<slug:inspection_slug>", views.InspectionDetailView.as_view(),
         name="inspection_detail"),
    path("inspections/<slug:inspection_slug>/update",
         views.InspectionUpdateView.as_view(), name="inspection_update"),
]
