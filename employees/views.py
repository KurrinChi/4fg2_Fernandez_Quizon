# employees/views.py
from django.shortcuts import render, get_object_or_404
from .models import Employee, Department, Position

def home(request):
    context = {
        "total_employees": Employee.objects.count(),
        "departments": Department.objects.order_by("name"),
    }
    return render(request, "employees/home.html", context)

def employee_list(request):
    employees = (
        Employee.objects.select_related("department", "position")
        .order_by("last_name", "first_name")
    )
    return render(request, "employees/employee_list.html", {"employees": employees})

def employee_detail(request, employee_id: str):
    employee = get_object_or_404(Employee, employee_id=employee_id)
    return render(request, "employees/employee_detail.html", {"employee": employee})
