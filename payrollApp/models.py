from django.db import models

class PayrollPeriod(models.Model):
	start_date = models.DateField()
	end_date = models.DateField()
	def __str__(self):
		return f"{self.start_date} - {self.end_date}"

class PayrollRun(models.Model):
	period = models.ForeignKey(PayrollPeriod, on_delete=models.CASCADE)
	run_date = models.DateField()
	def __str__(self):
		return f"Run {self.run_date} for {self.period}"

class EarningType(models.Model):
	name = models.CharField(max_length=100)
	def __str__(self):
		return self.name

class DeductionType(models.Model):
	name = models.CharField(max_length=100)
	def __str__(self):
		return self.name

class EmployeeEarning(models.Model):
	employee_id = models.CharField(max_length=20)
	earning_type = models.ForeignKey(EarningType, on_delete=models.PROTECT)
	amount = models.DecimalField(max_digits=10, decimal_places=2)
	def __str__(self):
		return f"{self.employee_id} - {self.earning_type}"

class EmployeeDeduction(models.Model):
	employee_id = models.CharField(max_length=20)
	deduction_type = models.ForeignKey(DeductionType, on_delete=models.PROTECT)
	amount = models.DecimalField(max_digits=10, decimal_places=2)
	def __str__(self):
		return f"{self.employee_id} - {self.deduction_type}"

class Payslip(models.Model):
	employee_id = models.CharField(max_length=20)
	payroll_run = models.ForeignKey(PayrollRun, on_delete=models.CASCADE)
	def __str__(self):
		return f"Payslip for {self.employee_id} ({self.payroll_run})"

class PayslipLine(models.Model):
	payslip = models.ForeignKey(Payslip, on_delete=models.CASCADE)
	description = models.CharField(max_length=200)
	amount = models.DecimalField(max_digits=10, decimal_places=2)
	def __str__(self):
		return f"{self.payslip}: {self.description}"
