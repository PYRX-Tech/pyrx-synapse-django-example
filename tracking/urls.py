from django.urls import path
from . import views

urlpatterns = [
    path("track", views.track_event),
    path("identify", views.identify_contact),
]
