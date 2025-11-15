# payrollApp/views.py
from collections import defaultdict
from django.shortcuts import render, get_object_or_404
from .models import Payslip
from employees.models import Employee

def payslip_list(request):
    payslips = (
        Payslip.objects.select_related("payroll_run", "payroll_run__period")
        .order_by("-payroll_run__period__start_date")
    )
    grouped = defaultdict(list)
    for p in payslips:
        grouped[p.employee_id].append(p)
    
    # Convert to list of (employee, payslips) tuples with net pay calculation
    result = []
    for employee_id, slips in grouped.items():
        try:
            employee = Employee.objects.get(employee_id=employee_id)
            for slip in slips:
                slip.net_pay = sum(float(line.amount) for line in slip.payslipline_set.all())
                slip.period = slip.payroll_run.period
            result.append((employee, slips))
        except Employee.DoesNotExist:
            pass
    
    return render(request, "payrollApp/payslip_list.html", {"grouped": result})

def payslip_detail(request, pk: int):
    payslip = get_object_or_404(Payslip, pk=pk)
    employee = Employee.objects.get(employee_id=payslip.employee_id)
    payslip.net_pay = sum(float(line.amount) for line in payslip.payslipline_set.all())
    context = {
        "payslip": payslip,
        "employee": employee,
    }
    return render(request, "payrollApp/payslip_detail.html", context)
