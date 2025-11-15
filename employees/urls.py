# employees/urls.py
from django.urls import path
from . import views

app_name = "employees"

urlpatterns = [
    path("", views.home, name="home"),
    path("list/", views.employee_list, name="list"),
    path("<str:employee_id>/", views.employee_detail, name="detail"),
]
