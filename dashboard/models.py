from django.utils import timezone
from django.db import models
# from django.contrib.contenttypes.models import ContentType
# from django.contrib.contenttypes import fields
from django.utils.translation import gettext_lazy as _
from app.models import SlugModel, UUIDModel
from django.conf import settings
from django.urls import reverse


class Condition(SlugModel):
    descritpion = models.CharField(max_length=300)

    def get_absolute_url(self):
        return reverse("condition_detail", kwargs={'condition_slug': self.slug})

    def get_absolute_update_url(self):
        return reverse("condition_update", kwargs={'condition_slug': self.slug})


# class Gate(SlugModel):
#     class Meta:
#         indexes = [
#             models.Index(fields=["content_type", "object_id"]),
#         ]

#     content_type = models.ForeignKey(
#         ContentType, on_delete=models.CASCADE)

#     object_id = models.PositiveIntegerField()

#     content_object = fields.GenericForeignKey(
#         "content_type", "object_id")


class Gate(SlugModel):
    conditions = models.ManyToManyField(Condition,
                                        related_name="gates")

    def get_absolute_url(self):
        return reverse("gate_detail", kwargs={'gate_slug': self.slug})

    def get_absolute_update_url(self):
        return reverse("gate_update", kwargs={'gate_slug': self.slug})


class Asset(SlugModel):
    def get_absolute_url(self):
        return reverse("asset_detail", kwargs={'asset_slug': self.slug})

    def get_absolute_update_url(self):
        return reverse("asset_update", kwargs={'asset_slug': self.slug})


class Project(SlugModel):
    assets = models.ManyToManyField(Asset,
                                    related_name="projects")

    def get_absolute_url(self):
        return reverse("project_detail", kwargs={'project_slug': self.slug})

    def get_absolute_update_url(self):
        return reverse("project_update", kwargs={'project_slug': self.slug})


class Release(SlugModel):
    date = models.DateTimeField(_("date"),
                                default=timezone.now)

    gates = models.ManyToManyField(Gate,
                                   related_name="releases", through="ReleaseGate")
    
    projects = models.ManyToManyField(Project,
                                related_name="releases")

    def get_absolute_url(self):
        return reverse("release_detail", kwargs={'release_slug': self.slug})

    def get_absolute_update_url(self):
        return reverse("release_update", kwargs={'release_slug': self.slug})


class ReleaseGate(UUIDModel):
    class Meta:
        verbose_name = "Release Gate"

    date = models.DateTimeField(
        _("date"), default=timezone.now)

    release = models.ForeignKey(Release, on_delete=models.CASCADE)

    gate = models.ForeignKey(Gate, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.release.name} | {self.gate.name}"


class Artifact(SlugModel):
    asset = models.ForeignKey(Asset,
                                on_delete=models.CASCADE)

    def get_absolute_url(self):
        return reverse("artifact_detail", kwargs={'artifact_slug': self.slug})

    def get_absolute_update_url(self):
        return reverse("artifact_update", kwargs={'artifact_slug': self.slug})


class Inspection(SlugModel):
    artifact = models.ForeignKey(Artifact,
                                 on_delete=models.CASCADE)

    approver = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)

    comments = models.TextField(_("comments"))

    def get_absolute_url(self):
        return reverse("inspection_detail", kwargs={'inspection_slug': self.slug})

    def get_absolute_update_url(self):
        return reverse("inspection_update", kwargs={'inspection_slug': self.slug})
