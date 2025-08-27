from .forms import CustomUserCreationForm, CustomAuthenticationForm, CustomPasswordResetForm, CustomSetPasswordForm
from .models import Profile, Team
from django.urls import reverse_lazy
# from django.conf import settings
from django.utils.translation import gettext_lazy as _
from django.views.generic import CreateView, TemplateView, RedirectView
from django.contrib.auth.views import PasswordResetView, LoginView, PasswordResetConfirmView
from django.views.generic import DetailView, CreateView, UpdateView, ListView
# from django.forms.models import model_to_dict
from django.urls import reverse
from django.utils.translation import gettext_lazy as _
from django.shortcuts import get_object_or_404
from django.contrib.auth import get_user_model
from app.mixins import PaginatedMixin
from .models import Team, Member
from .forms import TeamForm, MemberForm, MemberInvitationForm
# import requests
# from datetime import date


class CustomSignUpView(CreateView):
    form_class = CustomUserCreationForm
    success_url = reverse_lazy("login")
    template_name = "registration/signup.html"


class CustomPasswordResetView(PasswordResetView):
    form_class = CustomPasswordResetForm


class CustomLoginView(LoginView):
    form_class = CustomAuthenticationForm


class CustomPasswordResetConfirmView(PasswordResetConfirmView):
    form_class = CustomSetPasswordForm
    success_url = reverse_lazy("login")


class ProfileView(TemplateView):
    model = Profile

    title = _("User Profile")

    template_name = "profile.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['email'] = self.request.user.email
        return context


class SettingUpdateView(RedirectView):

    pattern_name = "dashboard"

    def post(self, request, *args, **kwargs):
        print("before", self.request.user.setting.current_team)
        team = request.GET.get('team')
        if team:
            team = Team.objects.get(slug=team)
            self.request.user.setting.current_team = team
            self.request.user.setting.save()
        print("after", self.request.user.setting.current_team)
        return super().get(request, *args, **kwargs)


# class GitHubCallbackView(TemplateView):
#     template_name = "github_callback.html"

#     def exchange_code(self, code):
#         params = {
#             "client_id": settings.CLIENT_ID,
#             "client_secret": settings.CLIENT_SECRET,
#             "code": code
#         }
# return requests.post("https://github.com/login/oauth/access_token",
# data=params, headers={"Accept": "application/json"})

#     def user_info(self, token):
#         auth = f"Bearer {token}"
# return requests.get("https://api.github.com/user", headers={"Accept":
# "application/json", "Content-Type": "application/json", "Authorization":
# auth})

#     def get(self, request, *args, **kwargs):
#         context = self.get_context_data(**kwargs)
#         code = request.GET.get('code')
#         token_data = self.exchange_code(code).json()

#         if token_data["access_token"]:
#             context["token"] = token_data["access_token"]

#             user_info = self.user_info(context["token"]).json()
#             context["handle"] = user_info["login"]
#             context["name"] = user_info["name"]

#         print(context)
#         return self.render_to_response(context)

User = get_user_model()  # Get the currently active user model


class TeamListView(PaginatedMixin, ListView):
    model = Team

    title = _("Team List")

    def create_url(self):
        return reverse("team_create")

    def get_queryset(self):
        return super().get_queryset().filter(user=self.request.user)


class TeamDetailView(DetailView):
    model = Team

    title = _("Team Detail")

    slug_field = 'slug'

    slug_url_kwarg = 'team_slug'

    # def tickets_registered(self):
    #     return sum(map(lambda registrant: registrant.num_of_units, self.get_object().registrant_set.all()))

    # def dict(self):
    #     return model_to_dict(self.get_object())


class TeamCreateView(CreateView):
    form_class = TeamForm

    model = Team

    title = _("Create Team")

    # def get_form_kwargs(self):
    #     kwargs = super(TeamCreateView, self).get_form_kwargs()
    #     kwargs['user'] = self.request.user  # the trick!
    #     return kwargs

    def cancel_url(self):
        return reverse('team_list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class TeamUpdateView(UpdateView):
    form_class = TeamForm
    model = Team

    title = _("Update Team")

    slug_field = 'slug'

    slug_url_kwarg = 'team_slug'

    def cancel_url(self):
        return reverse('team_detail', kwargs={'team_slug': self.get_object().slug})


class MemberListView(PaginatedMixin, ListView):
    model = Member

    title = _("Member List")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        team = get_object_or_404(Team, slug=self.kwargs['team_slug'])
        context['team'] = team
        return context

    def get_queryset(self):
        team = get_object_or_404(Team, user=self.request.user, slug=self.kwargs['team_slug'])
        return super().get_queryset().filter(team=team)


class MemberDetailView(DetailView):
    model = Member

    title = _("Member Detail")

    slug_field = 'slug'

    slug_url_kwarg = 'member_slug'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        team = get_object_or_404(Team, slug=self.kwargs['team_slug'])
        context['team'] = team
        return context

    # def tickets_registered(self):
    #     return sum(map(lambda registrant: registrant.num_of_units, self.get_object().registrant_set.all()))

    # def dict(self):
    #     return model_to_dict(self.get_object())


class MemberCreateView(CreateView):
    form_class = MemberInvitationForm

    model = Member

    title = _("Invite Member")

    # def get_form_kwargs(self):
    #     kwargs = super(MemberCreateView, self).get_form_kwargs()
    #     kwargs['user'] = self.request.user  # the trick!
    #     return kwargs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        team = get_object_or_404(Team, slug=self.kwargs['team_slug'])
        context['team'] = team
        return context

    def cancel_url(self):
        return reverse('member_list', kwargs={'team_slug': self.kwargs['team_slug']})

    def form_valid(self, form):
        team = get_object_or_404(Team, slug=self.kwargs['team_slug'])
        form.instance.team = team
        return super().form_valid(form)


class MemberUpdateView(UpdateView):
    form_class = MemberForm
    model = Member

    title = _("Update Member")

    slug_field = 'slug'

    slug_url_kwarg = 'member_slug'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        team = get_object_or_404(Team, slug=self.kwargs['team_slug'])
        context['team'] = team
        return context

    def cancel_url(self):
        return reverse(
            'member_detail',
            kwargs={
                'member_slug': self.get_object().slug,
                'team_slug': self.kwargs['team_slug']})


# class InvitationListView(PaginatedMixin, ListView):
#     model = Invitation

#     title = _("Invitation List")

#     def create_url(self):
#         return reverse("invitation_create")

#     def get_queryset(self):
#         return super().get_queryset().filter(user=self.request.user)


# class InvitationDetailView(DetailView):
#     model = Invitation

#     title = _("Invitation Detail")

#     slug_field = 'slug'

#     slug_url_kwarg = 'invitation_slug'

#     # def tickets_registered(self):
#     #     return sum(map(lambda registrant: registrant.num_of_units, self.get_object().registrant_set.all()))

#     # def dict(self):
#     #     return model_to_dict(self.get_object())


# class InvitationCreateView(CreateView):
#     form_class = InvitationForm

#     model = Invitation

#     title = _("Create Invitation")

#     # def get_form_kwargs(self):
#     #     kwargs = super(InvitationCreateView, self).get_form_kwargs()
#     #     kwargs['user'] = self.request.user  # the trick!
#     #     return kwargs

#     def cancel_url(self):
#         return reverse('invitation_list')

#     def form_valid(self, form):
#         form.instance.user = self.request.user
#         return super().form_valid(form)


# class InvitationUpdateView(UpdateView):
#     form_class = InvitationForm
#     model = Invitation

#     title = _("Update Invitation")

#     slug_field = 'slug'

#     slug_url_kwarg = 'invitation_slug'

#     def cancel_url(self):
#         return reverse('invitation_detail', kwargs={'invitation_slug': self.get_object().slug})
