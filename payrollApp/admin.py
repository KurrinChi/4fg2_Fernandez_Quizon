# payrollApp/admin.py
from django.contrib import admin
from .models import PayrollPeriod, PayrollRun, EarningType, DeductionType, EmployeeEarning, EmployeeDeduction, Payslip, PayslipLine
admin.site.register([PayrollPeriod, PayrollRun, EarningType, DeductionType, EmployeeEarning, EmployeeDeduction, Payslip, PayslipLine])
