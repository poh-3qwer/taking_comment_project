from django.urls import path
from comment_project import views

urlpatterns = [
    path("", views.products_list, name = 'products_list'),
    path("product_details/<int:id>/", views.details, name = 'product_details'),
]