
from django.urls import path
from .views import *
urlpatterns = [
    path('get_product/',get_product, name="get_product"),
    path('create_product/',create_product, name="create_product"),
    path('update_product/<int:pk>/', update_product, name="update_product"),
    path('delete_product/<int:pk>/', delete_product, name="delete_product"),

    #brand
    path('get_brand/',get_brand, name="get_brand"),
    path('create_brand/',create_brand, name="create_brand"),

    path('delete_brand_warning/<int:pk>/', delete_brand_warning, name="delete_brand"),
    path('delete_brand/<int:pk>/', delete_brand, name="delete_brand"),
    
    path('get_category/',get_category, name="get_category"),
    path('create_category/',create_category, name="create_category"),
    path('update_category/<int:pk>/', update_category, name="update_category"),
    path('delete_category/<int:pk>/', delete_category, name="delete_category"),
]
