# payrollApp/urls.py
from django.urls import path
from . import views

app_name = "payrollApp"

urlpatterns = [
    path("payslips/", views.payslip_list, name="payslip_list"),
    path("payslips/<int:pk>/", views.payslip_detail, name="payslip_detail"),
]
