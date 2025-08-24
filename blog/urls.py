from django.urls import path
from .views import *
urlpatterns = [
    path('get_category/',get_category, name="get_category"),
    path('get_post/',get_post, name="get_post"),
    path('get_author/',get_author, name="get_author"),

    path('create_author/',create_author, name="create_author"),
    path('create_category/',create_category, name="create_category"),
    path('create_post/',create_post, name="create_post"),

    path('update_author/<int:pk>/', update_author, name='update_author'),
    path('update_category/<int:pk>/', update_category, name='update_category'),
    path('update_post/<int:pk>/', update_post, name='update_post'),

    path('delete_post/<int:pk>/', delete_post, name="delete_post"),
    path('delete_author/<int:pk>/', delete_author, name="delete_author"),
    path('delete_category/<int:pk>/', delete_category, name="delete_category"),

]