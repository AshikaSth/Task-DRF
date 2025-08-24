from django.urls import path
from .views import *
urlpatterns = [
    path('get_book/',get_book, name="get_book"),
    path('get_borrowing/',get_borrowing, name="get_borrowing"),
    path('get_member/',get_member, name="get_member"),
    path('get_publisher/',get_publisher, name="get_publisher"),
    path('get_author/',get_author, name="get_author"),

    path('create_book/',create_book, name="create_book"),
    path('create_borrowing/',create_borrowing, name="create_borrowing"),
    path('create_member/',create_member, name="create_member"),
    path('create_publisher/',create_publisher, name="create_publisher"),
    path('create_author/',create_author, name="create_author"),

    path('update_book/<int:pk>/', update_book, name="update_book"),
    path('update_borrowing/<int:pk>/', update_borrowing, name="update_borrowing"),
    path('update_member/<int:pk>/', update_member, name="update_member"),
    path('update_publisher/<int:pk>/', update_publisher, name="update_publisher"),
    path('update_author/<int:pk>/', update_author, name="update_author"),

    path('delete_book/<int:pk>/', delete_book, name="delete_book"),
    path('delete_borrowing/<int:pk>/', delete_borrowing, name="delete_borrowing"),
    path('delete_publisher/<int:pk>/', delete_publisher, name="delete_publisher"),
    path('delete_member/<int:pk>/', delete_member, name="delete_member"),
    path('delete_author/<int:pk>/', delete_author, name="delete_author"),


]    