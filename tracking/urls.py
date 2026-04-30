from django.urls import path
from . import views

urlpatterns = [
    # Core
    path("track", views.track_event),
    path("track/batch", views.track_batch),
    path("identify", views.identify_contact),
    path("identify/batch", views.identify_batch),
    path("send", views.send_email),
    # Contacts
    path("contacts", views.list_contacts),
    path("contacts/<str:contact_id>", views.get_contact),
    path("contacts/<str:external_id>/update", views.update_contact),
    path("contacts/<str:external_id>/delete", views.delete_contact),
    # Templates
    path("templates", views.list_templates),
    path("templates/create", views.create_template),
    path("templates/<str:slug>", views.get_template),
    path("templates/<str:slug>/update", views.update_template),
    path("templates/<str:slug>/delete", views.delete_template),
    path("templates/<str:slug>/preview", views.preview_template),
]
