from django import forms
from django.forms import widgets
from app.forms import FORM_CLASS
from .models import Release, Project, Artifact, Asset, Condition, Inspection, Gate #, ReleaseGate
from .widgets import DateTimeInput


class ReleaseForm(forms.ModelForm):
    class Meta:
        model = Release
        fields = ["name", "date", "projects", "gates"]
        widgets = {
            "name": forms.TextInput(attrs={"class": FORM_CLASS, "placeholder": "Name"}),
            "date": DateTimeInput(attrs={"class": FORM_CLASS, "placeholder": "Date", "step": 1}),
            "projects": widgets.CheckboxSelectMultiple(attrs={"class": "mt-1 mr-2", "placeholder": "Projects"}),
            "gates": widgets.CheckboxSelectMultiple(attrs={"class": "mt-1 mr-2", "placeholder": "Gates"}),
        }


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ["name", "assets"]
        widgets = {
            "name": forms.TextInput(attrs={"class": FORM_CLASS, "placeholder": "Name"}),
            "assets": widgets.CheckboxSelectMultiple(attrs={"class": "mt-1 mr-2", "placeholder": "Assets"}),
        }


class ArtifactForm(forms.ModelForm):
    class Meta:
        model = Artifact
        fields = ["name"]
        widgets = {
            "name": forms.TextInput(attrs={"class": FORM_CLASS, "placeholder": "Name"}),
            "asset": widgets.Select(attrs={"class": FORM_CLASS, "placeholder": "Asset"}),
        }


class AssetForm(forms.ModelForm):
    class Meta:
        model = Asset
        fields = ["name"]
        widgets = {
            "name": forms.TextInput(attrs={"class": FORM_CLASS, "placeholder": "Name"}),
        }


class GateForm(forms.ModelForm):
    class Meta:
        model = Gate
        fields = ["name", "conditions"]
        widgets = {
            "name": forms.TextInput(attrs={"class": FORM_CLASS, "placeholder": "Name"}),
            "conditions": widgets.CheckboxSelectMultiple(attrs={"class": "mt-1 mr-2", "placeholder": "Conditions"}),
        }


# class ReleaseGateForm(forms.ModelForm):
#     class Meta:
#         model = ReleaseGate
#         fields = ["date"]
#         widgets = {
#             "date": DateTimeInput(attrs={"class": FORM_CLASS, "placeholder": "Due Date", "step": 1}),
#         }



class ConditionForm(forms.ModelForm):
    class Meta:
        model = Condition
        fields = ["name"]
        widgets = {
            "name": forms.TextInput(attrs={"class": FORM_CLASS, "placeholder": "Name"}),
        }


class InspectionForm(forms.ModelForm):
    class Meta:
        model = Inspection
        fields = ["name", "artifact", "approver", "comments"]
        widgets = {
            "name": forms.TextInput(attrs={"class": FORM_CLASS, "placeholder": "Name"}),
            "artifact": widgets.Select(attrs={"class": FORM_CLASS, "placeholder": "Artifact"}),
            "approver": widgets.Select(attrs={"class": FORM_CLASS, "placeholder": "Approver"}),
            "comments": widgets.Textarea(attrs={"class": FORM_CLASS, "placeholder": "Comments"}),
        }
