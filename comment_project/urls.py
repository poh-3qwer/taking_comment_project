from django.urls import path
from comment_project import views

urlpatterns = [
    path("", views.products_list, name = 'products_list'),
]