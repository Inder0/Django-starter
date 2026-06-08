from django.urls import path
from .views import *

urlpatterns = [
    path('',profile,name="profile"),
    path('profile-edit/',ProfileEditView.as_view(),name="profile-edit"),
]

