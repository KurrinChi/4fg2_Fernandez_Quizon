# employees/admin.py
from django.contrib import admin
from .models import Department, Position, Employee, Attendance, Overtime, LeaveType, LeaveRequest
admin.site.register([Department, Position, Employee, Attendance, Overtime, LeaveType, LeaveRequest])

