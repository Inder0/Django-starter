from django.contrib import messages
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse, reverse_lazy
from django.views.generic import UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Profile
from .forms import ProfileForm
from django.contrib.auth.decorators import login_required

# Create your views here.
def profile(request,username=None):
    if username:
        profile=get_object_or_404(Profile,user__username=username)
    else:
        try:
            profile=request.user.profile
        except Profile.DoesNotExist:
            return redirect("account_login")
    return render(request,'users/profile.html',{'profile':profile})

@login_required
def my_profile(request):
    return render(
        request,
        "users/profile.html",
        {"profile": request.user.profile}
    )

class ProfileEditView(LoginRequiredMixin, UpdateView):
    form_class=ProfileForm
    template_name='users/partials/edit_profile.html'
    success_url = reverse_lazy("profile")

    def dispatch(self, request, *args, **kwargs):
        if (
            request.resolver_match.url_name == "profile-onboarding" 
            and request.user.profile.onboarding_completed
        ):
            return redirect("profile")
        return super().dispatch(request, *args, **kwargs)

    def get_template_names(self):
        if self.request.htmx:
            return ["users/partials/edit_profile.html"]
        return ["users/onboarding.html"]
        
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["onboarding"] = self.request.resolver_match.url_name == "profile-onboarding"
        return context

    def get_object(self, queryset=None):
        return self.request.user.profile
    
    def form_valid(self, form):
        profile = form.save(commit=False)
        if self.request.resolver_match.url_name=="profile-onboarding":
            profile.onboarding_completed = True 
        profile.save()
        messages.success(self.request, "Profile updated successfully.")
        if self.request.htmx:
            response = HttpResponse()
            response["HX-Refresh"] = "true"
            return response
        
        return redirect("profile")
    
    def form_invalid(self, form):
        print(form.errors)
        return super().form_invalid(form)
