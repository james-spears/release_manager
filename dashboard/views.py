from django.views.generic import TemplateView
from django.views.generic import DetailView, CreateView, UpdateView, ListView
from django.shortcuts import redirect
from django.utils.translation import gettext_lazy as _
from django.urls import reverse
from app.mixins import PaginatedMixin
from accounts.models import Profile
from .models import Condition, Release, Gate, Project, Asset, Artifact, Inspection
from .forms import ConditionForm, ReleaseForm, GateForm, ProjectForm, AssetForm, ArtifactForm, InspectionForm


class DashboardView(TemplateView):

    # slug_url_kwarg = 'organization_slug'

    # slug_field = 'slug'

    template_name = "dashboard/index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['email'] = self.request.user.email
        context['created_at'] = Profile.objects.get(
            user=self.request.user).created_at
        return context

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('home')
        return super().dispatch(request, *args, **kwargs)


class DashboardTextMixin(PaginatedMixin):
    def text(self):
        return {
            'back': _("Back"),
            'edit': _("Edit"),
            'no_records_message': _("There are currently no records to display"),
            'create': _("Create"),
            'created': _("Created:"),
            'home': _("Home"),
            'active': _("Active"),
            'save': _("Save")
        }

# ---------------------------------------------------------------------
# -------------------------- RELEASE ---------------------------------
# ---------------------------------------------------------------------


class ReleaseListView(DashboardTextMixin, PaginatedMixin, ListView):
    model = Release

    def create_url(self):
        return reverse("release_create")

    def cancel_url(self):
        return reverse('release_list')

    def text(self):
        return {
            **super().text(),
            'title': _("Release List"),
            'header': _("All Releases"),
            'description': _("A pageable view of all your Releases."),
        }


class ReleaseDetailView(DashboardTextMixin, DetailView):
    model = Release

    slug_field = 'slug'

    slug_url_kwarg = 'release_slug'

    def cancel_url(self):
        return reverse('release_list')
    
    def update_url(self):
        return reverse('release_update', kwargs={'release_slug': self.get_object().slug})

    def text(self):
        return {
            **super().text(),
            'title': _("Release Detail"),
            'header': _("Release Information"),
            'description': _("View details about your Release here."),
            'parent_view_title': _("Release List")
        }


class ReleaseCreateView(DashboardTextMixin, CreateView):
    form_class = ReleaseForm

    model = Release

    def cancel_url(self):
        return reverse('release_list')

    # def form_valid(self, form):
    #     form.instance.user = self.request.user
    #     return super().form_valid(form)

    def text(self):
        return {
            **super().text(),
            'title': _("Create Release"),
            'header': _("Release Information"),
            'description': _("View details about your Release here."),
            'parent_view_title': _("Release List")
        }


class ReleaseUpdateView(DashboardTextMixin, UpdateView):
    form_class = ReleaseForm

    model = Release

    slug_field = 'slug'

    slug_url_kwarg = 'release_slug'

    def cancel_url(self):
        return reverse('release_detail', kwargs={'release_slug': self.get_object().slug})

    def text(self):
        return {
            **super().text(),
            'title': _("Update Release"),
            'header': _("Release Information"),
            'description': _("View details about your Release here."),
            'parent_view_title': _("Release List")
        }


# ---------------------------------------------------------------------
# -------------------------- Gate -------------------------------------
# ---------------------------------------------------------------------
class GateListView(DashboardTextMixin, PaginatedMixin, ListView):
    model = Gate

    def create_url(self):
        return reverse("gate_create")

    def cancel_url(self):
        return reverse('gate_list')

    def text(self):
        return {
            **super().text(),
            'title': _("Gate List"),
            'header': _("All Gates"),
            'description': _("A pageable view of all your Gates."),
        }


class GateDetailView(DashboardTextMixin, DetailView):
    model = Gate

    slug_field = 'slug'

    slug_url_kwarg = 'gate_slug'

    def cancel_url(self):
        return reverse('gate_list')
    
    def update_url(self):
        return reverse('gate_update', kwargs={'gate_slug': self.get_object().slug})

    def text(self):
        return {
            **super().text(),
            'title': _("Gate Detail"),
            'header': _("Gate Information"),
            'description': _("View details about your Gate here."),
            'parent_view_title': _("Gate List")
        }


class GateCreateView(DashboardTextMixin, CreateView):
    form_class = GateForm

    model = Gate

    def cancel_url(self):
        return reverse('gate_list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def text(self):
        return {
            **super().text(),
            'title': _("Create Gate"),
            'header': _("Gate Information"),
            'description': _("View details about your Gate here."),
            'parent_view_title': _("Gate List")
        }


class GateUpdateView(DashboardTextMixin, UpdateView):
    form_class = GateForm

    model = Gate

    slug_field = 'slug'

    slug_url_kwarg = 'gate_slug'

    def cancel_url(self):
        return reverse('gate_detail', kwargs={'gate_slug': self.get_object().slug})

    def text(self):
        return {
            **super().text(),
            'title': _("Update Gate"),
            'header': _("Gate Information"),
            'description': _("View details about your Gate here."),
            'parent_view_title': _("Gate List")
        }


# ---------------------------------------------------------------------
# -------------------------- CONDITION -------------------------------
# ---------------------------------------------------------------------


class ConditionListView(DashboardTextMixin, PaginatedMixin, ListView):
    model = Condition

    def create_url(self):
        return reverse("condition_create")

    def cancel_url(self):
        return reverse('condition_list')

    def text(self):
        return {
            **super().text(),
            'title': _("Condition List"),
            'header': _("All Conditions"),
            'description': _("A pageable view of all your Conditions."),
        }


class ConditionDetailView(DashboardTextMixin, DetailView):
    model = Condition

    slug_field = 'slug'

    slug_url_kwarg = 'condition_slug'

    def cancel_url(self):
        return reverse('condition_list')

    def update_url(self):
        return reverse('condition_update', kwargs={'condition_slug': self.get_object().slug})

    def text(self):
        return {
            **super().text(),
            'title': _("Condition Detail"),
            'header': _("Condition Information"),
            'description': _("View details about your Condition here."),
            'parent_view_title': _("Condition List")
        }


class ConditionCreateView(DashboardTextMixin, CreateView):
    form_class = ConditionForm

    model = Condition

    def cancel_url(self):
        return reverse('condition_list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def text(self):
        return {
            **super().text(),
            'title': _("Create Condition"),
            'header': _("Condition Information"),
            'description': _("View details about your Condition here."),
            'parent_view_title': _("Condition List")
        }


class ConditionUpdateView(DashboardTextMixin, UpdateView):
    form_class = ConditionForm

    model = Condition

    slug_field = 'slug'

    slug_url_kwarg = 'condition_slug'

    def cancel_url(self):
        return reverse('condition_detail', kwargs={'condition_slug': self.get_object().slug})

    def text(self):
        return {
            **super().text(),
            'title': _("Update Condition"),
            'header': _("Condition Information"),
            'description': _("View details about your Condition here."),
            'parent_view_title': _("Condition List")
        }

# ---------------------------------------------------------------------
# -------------------------- PROJECT ----------------------------------
# ---------------------------------------------------------------------


class ProjectListView(DashboardTextMixin, PaginatedMixin, ListView):
    model = Project

    def create_url(self):
        return reverse("project_create")

    def cancel_url(self):
        return reverse('project_list')

    def text(self):
        return {
            **super().text(),
            'title': _("Project List"),
            'header': _("All Projects"),
            'description': _("A pageable view of all your Projects."),
        }


class ProjectDetailView(DashboardTextMixin, DetailView):
    model = Project

    slug_field = 'slug'

    slug_url_kwarg = 'project_slug'

    def cancel_url(self):
        return reverse('project_list')
    
    def update_url(self):
        return reverse('project_update', kwargs={'project_slug': self.get_object().slug})

    def text(self):
        return {
            **super().text(),
            'title': _("Project Detail"),
            'header': _("Project Information"),
            'description': _("View details about your Project here."),
            'parent_view_title': _("Project List")
        }


class ProjectCreateView(DashboardTextMixin, CreateView):
    form_class = ProjectForm

    model = Project

    def cancel_url(self):
        return reverse('project_list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def text(self):
        return {
            **super().text(),
            'title': _("Create Project"),
            'header': _("Project Information"),
            'description': _("View details about your Project here."),
            'parent_view_title': _("Project List")
        }


class ProjectUpdateView(DashboardTextMixin, UpdateView):
    form_class = ProjectForm

    model = Project

    slug_field = 'slug'

    slug_url_kwarg = 'project_slug'

    def cancel_url(self):
        return reverse('project_detail', kwargs={'project_slug': self.get_object().slug})

    def text(self):
        return {
            **super().text(),
            'title': _("Update Project"),
            'header': _("Project Information"),
            'description': _("View details about your Project here."),
            'parent_view_title': _("Project List")
        }


# ---------------------------------------------------------------------
# -------------------------- ASSET ------------------------------------
# ---------------------------------------------------------------------


class AssetListView(DashboardTextMixin, PaginatedMixin, ListView):
    model = Asset

    def create_url(self):
        return reverse("asset_create")

    def cancel_url(self):
        return reverse('asset_list')

    def text(self):
        return {
            **super().text(),
            'title': _("Asset List"),
            'header': _("All Assets"),
            'description': _("A pageable view of all your Assets."),
        }


class AssetDetailView(DashboardTextMixin, DetailView):
    model = Asset

    slug_field = 'slug'

    slug_url_kwarg = 'asset_slug'

    def cancel_url(self):
        return reverse('asset_list')
    
    def update_url(self):
        return reverse('asset_update', kwargs={'asset_slug': self.get_object().slug})

    def text(self):
        return {
            **super().text(),
            'title': _("Asset Detail"),
            'header': _("Asset Information"),
            'description': _("View details about your Asset here."),
            'parent_view_title': _("Asset List")
        }


class AssetCreateView(DashboardTextMixin, CreateView):
    form_class = AssetForm

    model = Asset

    def cancel_url(self):
        return reverse('asset_list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def text(self):
        return {
            **super().text(),
            'title': _("Create Asset"),
            'header': _("Asset Information"),
            'description': _("View details about your Asset here."),
            'parent_view_title': _("Asset List")
        }


class AssetUpdateView(DashboardTextMixin, UpdateView):
    form_class = AssetForm

    model = Asset

    slug_field = 'slug'

    slug_url_kwarg = 'asset_slug'

    def cancel_url(self):
        return reverse('asset_detail', kwargs={'asset_slug': self.get_object().slug})

    def text(self):
        return {
            **super().text(),
            'title': _("Update Asset"),
            'header': _("Asset Information"),
            'description': _("View details about your Asset here."),
            'parent_view_title': _("Asset List")
        }


# ---------------------------------------------------------------------
# -------------------------- ARTIFACT ---------------------------------
# ---------------------------------------------------------------------


class ArtifactListView(DashboardTextMixin, PaginatedMixin, ListView):
    model = Artifact

    def create_url(self):
        return reverse("artifact_create")

    def cancel_url(self):
        return reverse('artifact_list')

    def text(self):
        return {
            **super().text(),
            'title': _("Artifact List"),
            'header': _("All Artifacts"),
            'description': _("A pageable view of all your Artifacts."),
        }


class ArtifactDetailView(DashboardTextMixin, DetailView):
    model = Artifact

    slug_field = 'slug'

    slug_url_kwarg = 'artifact_slug'

    def cancel_url(self):
        return reverse('artifact_list')
    
    def update_url(self):
        return reverse('artifact_update', kwargs={'artifact_slug': self.get_object().slug})

    def text(self):
        return {
            **super().text(),
            'title': _("Artifact Detail"),
            'header': _("Artifact Information"),
            'description': _("View details about your Artifact here."),
            'parent_view_title': _("Artifact List")
        }


class ArtifactCreateView(DashboardTextMixin, CreateView):
    form_class = ArtifactForm

    model = Artifact

    def cancel_url(self):
        return reverse('artifact_list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def text(self):
        return {
            **super().text(),
            'title': _("Create Artifact"),
            'header': _("Artifact Information"),
            'description': _("View details about your Artifact here."),
            'parent_view_title': _("Artifact List")
        }


class ArtifactUpdateView(DashboardTextMixin, UpdateView):
    form_class = ArtifactForm

    model = Artifact

    slug_field = 'slug'

    slug_url_kwarg = 'artifact_slug'

    def cancel_url(self):
        return reverse('artifact_detail', kwargs={'artifact_slug': self.get_object().slug})

    def text(self):
        return {
            **super().text(),
            'title': _("Update Artifact"),
            'header': _("Artifact Information"),
            'description': _("View details about your Artifact here."),
            'parent_view_title': _("Artifact List")
        }


# ---------------------------------------------------------------------
# -------------------------- INSPECTION -------------------------------
# ---------------------------------------------------------------------


class InspectionListView(DashboardTextMixin, PaginatedMixin, ListView):
    model = Inspection

    def create_url(self):
        return reverse("inspection_create")

    def cancel_url(self):
        return reverse('inspection_list')

    def text(self):
        return {
            **super().text(),
            'title': _("Inspection List"),
            'header': _("All Inspections"),
            'description': _("A pageable view of all your Inspections."),
        }


class InspectionDetailView(DashboardTextMixin, DetailView):
    model = Inspection

    slug_field = 'slug'

    slug_url_kwarg = 'inspection_slug'

    def cancel_url(self):
        return reverse('inspection_list')
    
    def update_url(self):
        return reverse('inspection_update', kwargs={'inspection_slug': self.get_object().slug})

    def text(self):
        return {
            **super().text(),
            'title': _("Inspection Detail"),
            'header': _("Inspection Information"),
            'description': _("View details about your Inspection here."),
            'parent_view_title': _("Inspection List")
        }


class InspectionCreateView(DashboardTextMixin, CreateView):
    form_class = InspectionForm

    model = Inspection

    def cancel_url(self):
        return reverse('inspection_list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def text(self):
        return {
            **super().text(),
            'title': _("Create Inspection"),
            'header': _("Inspection Information"),
            'description': _("View details about your Inspection here."),
            'parent_view_title': _("Inspection List")
        }


class InspectionUpdateView(DashboardTextMixin, UpdateView):
    form_class = InspectionForm

    model = Inspection

    slug_field = 'slug'

    slug_url_kwarg = 'inspection_slug'

    def cancel_url(self):
        return reverse('inspection_detail', kwargs={'inspection_slug': self.get_object().slug})

    def text(self):
        return {
            **super().text(),
            'title': _("Update Inspection"),
            'header': _("Inspection Information"),
            'description': _("View details about your Inspection here."),
            'parent_view_title': _("Inspection List")
        }
