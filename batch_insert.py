import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Payroll.settings')
django.setup()

from employees.models import Department, Position, Employee, Attendance, Overtime, LeaveType, LeaveRequest
from payrollApp.models import PayrollPeriod, PayrollRun, EarningType, DeductionType, EmployeeEarning, EmployeeDeduction, Payslip, PayslipLine
from datetime import date, timedelta
from decimal import Decimal

# Clear existing data (optional)
print("Creating departments and positions...")
dept_it = Department.objects.create(name="Information Technology", code="IT")
dept_hr = Department.objects.create(name="Human Resources", code="HR")
dept_sales = Department.objects.create(name="Sales", code="SALES")

pos_dev = Position.objects.create(title="Software Developer")
pos_analyst = Position.objects.create(title="Business Analyst")
pos_manager = Position.objects.create(title="Manager")

# Create leave types
print("Creating leave types...")
leave_sick = LeaveType.objects.create(name="Sick Leave")
leave_vacation = LeaveType.objects.create(name="Vacation")

# Create earning and deduction types
print("Creating earning and deduction types...")
earning_base = EarningType.objects.create(name="Base Salary")
earning_bonus = EarningType.objects.create(name="Bonus")
deduction_tax = DeductionType.objects.create(name="Income Tax")
deduction_sss = DeductionType.objects.create(name="SSS")

# Create 6 employees
print("Creating 6 employees...")
employees_data = [
    {"id": "EMP001", "first": "John", "last": "Doe", "dept": dept_it, "pos": pos_dev},
    {"id": "EMP002", "first": "Jane", "last": "Smith", "dept": dept_hr, "pos": pos_manager},
    {"id": "EMP003", "first": "Robert", "last": "Johnson", "dept": dept_sales, "pos": pos_analyst},
    {"id": "EMP004", "first": "Maria", "last": "Garcia", "dept": dept_it, "pos": pos_dev},
    {"id": "EMP005", "first": "Michael", "last": "Brown", "dept": dept_sales, "pos": pos_analyst},
    {"id": "EMP006", "first": "Sarah", "last": "Davis", "dept": dept_hr, "pos": pos_manager},
]

employees = []
for emp_data in employees_data:
    emp = Employee.objects.create(
        employee_id=emp_data["id"],
        first_name=emp_data["first"],
        last_name=emp_data["last"],
        department=emp_data["dept"],
        position=emp_data["pos"],
        employment_status="ACTIVE",
        hire_date=date(2022, 1, 15),
        sss_number=f"SSS-{emp_data['id']}",
        philhealth_number=f"PH-{emp_data['id']}",
        pagibig_number=f"PAGIBIG-{emp_data['id']}",
        tin_number=f"TIN-{emp_data['id']}",
    )
    employees.append(emp)

# Create payroll periods (3 periods)
print("Creating payroll periods...")
period1 = PayrollPeriod.objects.create(
    start_date=date(2025, 1, 1),
    end_date=date(2025, 1, 15)
)
period2 = PayrollPeriod.objects.create(
    start_date=date(2025, 1, 16),
    end_date=date(2025, 1, 31)
)
period3 = PayrollPeriod.objects.create(
    start_date=date(2025, 2, 1),
    end_date=date(2025, 2, 15)
)

# Create payroll runs (one per period)
print("Creating payroll runs...")
run1 = PayrollRun.objects.create(period=period1, run_date=date(2025, 1, 16))
run2 = PayrollRun.objects.create(period=period2, run_date=date(2025, 2, 1))
run3 = PayrollRun.objects.create(period=period3, run_date=date(2025, 2, 16))

# Create 18 payslips (6 employees x 3 periods = 18 payslips)
print("Creating 18 payslips with earnings and deductions...")
payroll_runs = [run1, run2, run3]
payslip_count = 0

for run_idx, payroll_run in enumerate(payroll_runs):
    for emp in employees:
        payslip = Payslip.objects.create(
            employee_id=emp.employee_id,
            payroll_run=payroll_run
        )
        
        # Create payslip lines (earnings)
        PayslipLine.objects.create(
            payslip=payslip,
            description="Base Salary",
            amount=Decimal("50000.00")
        )
        PayslipLine.objects.create(
            payslip=payslip,
            description="Bonus",
            amount=Decimal("5000.00")
        )
        
        # Create payslip lines (deductions)
        PayslipLine.objects.create(
            payslip=payslip,
            description="Income Tax",
            amount=Decimal("-5000.00")
        )
        PayslipLine.objects.create(
            payslip=payslip,
            description="SSS",
            amount=Decimal("-1350.00")
        )
        
        # Create employee earnings and deductions
        EmployeeEarning.objects.create(
            employee_id=emp.employee_id,
            earning_type=earning_base,
            amount=Decimal("50000.00")
        )
        EmployeeEarning.objects.create(
            employee_id=emp.employee_id,
            earning_type=earning_bonus,
            amount=Decimal("5000.00")
        )
        
        EmployeeDeduction.objects.create(
            employee_id=emp.employee_id,
            deduction_type=deduction_tax,
            amount=Decimal("5000.00")
        )
        EmployeeDeduction.objects.create(
            employee_id=emp.employee_id,
            deduction_type=deduction_sss,
            amount=Decimal("1350.00")
        )
        
        payslip_count += 1

print(f"\n✓ Successfully created:")
print(f"  - {len(employees)} employees")
print(f"  - {payslip_count} payslips")
print(f"  - Departments, Positions, Leave Types, Earning/Deduction Types")
print("\nDatabase population complete!")
