
from django.urls import path
from .views import *
urlpatterns = [
    path('get_venue/',get_venue, name="get_venue"),
    path('get_attendee/',get_attendee, name="get_attendee"),
    path('get_registration/',get_registration, name="get_registration"),
    path('get_event/',get_event, name="get_event"),
    path('get_organizer/',get_organizer, name="get_organizer"),

    path('create_event/',create_event, name="create_event"),
    path('create_organizer/',create_organizer, name="create_organizer"),
    path('create_venue/',create_venue, name="create_venue"),
    path('create_registration/',create_registration, name="create_registration"),
    path('create_attendee/',create_attendee, name="create_attendee"),

    path('update_venue/<int:pk>/', update_venue, name="update_venue"),
    path('update_organizer/<int:pk>/', update_organizer, name="update_organizer"),
    path('update_event/<int:pk>/', update_event, name="update_event"),
    path('update_registration/<int:pk>/', update_registration, name="update_registration"),
    path('update_attendee/<int:pk>/', update_attendee, name="update_attendee"),

    path('delete_venue/<int:pk>/', delete_venue, name="delete_venue"),
    path('delete_organizer/<int:pk>/', delete_organizer, name="delete_organizer"),
    path('delete_event/<int:pk>/', delete_event, name="delete_event"),
    path('delete_registration/<int:pk>/', delete_registration, name="delete_registration"),
    path('delete_attendee/<int:pk>/', delete_attendee, name="delete_attendee"),

]