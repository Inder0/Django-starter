from django.urls import path
from .views import ProfileEditView, my_profile, profile

urlpatterns = [
    path('profile-edit/',ProfileEditView.as_view(),name="profile-edit"),
    path('onboarding/',ProfileEditView.as_view(),name="profile-onboarding"),
    path("you/", my_profile, name="profile"),
    path("@<str:username>/", profile, name="profile-detail")
]
