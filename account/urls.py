from django.urls import path
from . import views

app_name="account"

urlpatterns = [
    path("", views.account_list, name="account_list"),
    path("insert/", views.insert_form, name="insert_form"),
    path("insert/save/", views.insert, name="insert"),
    path("<int:account_id>/", views.detail, name="detail"),
    path("<int:account_id>/edit/", views.edit_form, name="edit_form"),
    path("<int:account_id>/update/", views.update, name="update"),
    path("<int:account_id>/delete/", views.delete, name="delete"),
]