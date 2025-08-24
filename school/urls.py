from django.urls import path
from .views import *
urlpatterns=[
    path('create_student/', create_student, name="create_student"),
    path('get_student/', get_student, name="get_student"),
    path('update_student/<int:pk>/', update_student, name="update_student"),
    path('delete_student/<int:pk>/', delete_student, name="delete_student"),

    path('get_department/', get_department, name="get_department"),
    path('create_department/', create_department, name="create_department"),
    path('update_department/<int:pk>/', update_department, name="update_department"),
    path('delete_department/<int:pk>/', delete_department, name="delete_department"),

    path('get_course/', get_course, name="get_course"),
    path('create_course/', create_course, name="create_course"),
    path('update_course/<int:pk>/', update_course, name="update_course"),
    path('delete_course/<int:pk>/', delete_course, name="delete_course"),

    path('get_enrollment/', get_enrollment, name="get_enrollment"),
    path('create_enrollment/', create_enrollment, name="create_enrollment"),
    path('update_enrollment/<int:pk>/', update_enrollment, name="update_enrollment"),
    path('delete_enrollment/<int:pk>/', delete_enrollment, name="delete_enrollment"),
]