from django.contrib import messages
from django.http import HttpResponse
from django.shortcuts import render
from django.views.generic import UpdateView
from .models import Profile
from .forms import ProfileForm

# Create your views here.
def profile(request):
    profile=request.user.profile
    return render(request,'users/profile.html',{'profile':profile})

class ProfileEditView(UpdateView):
    form_class=ProfileForm
    template_name='users/partials/edit_profile.html'
    

    def get_object(self, queryset=None):
        return self.request.user.profile
    
    def form_valid(self, form):
        if form.has_changed():
            form.save()
            messages.success(self.request, "Profile updated successfully.")

        response = HttpResponse()
        response["HX-Refresh"] = "true"
        return response


