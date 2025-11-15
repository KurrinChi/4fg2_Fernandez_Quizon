from django.db import models


class Department(models.Model):
	name = models.CharField(max_length=100)
	code = models.CharField(max_length=20, blank=True)

	def __str__(self) -> str:
		return f"{self.name}"


class Position(models.Model):
	title = models.CharField(max_length=100)

	def __str__(self) -> str:
		return self.title


class Employee(models.Model):
	EMPLOYMENT_STATUS_CHOICES = [
		("ACTIVE", "Active"),
		("INACTIVE", "Inactive"),
		("RESIGNED", "Resigned"),
	]

	employee_id = models.CharField(max_length=20, unique=True)
	first_name = models.CharField(max_length=50)
	last_name = models.CharField(max_length=50)
	department = models.ForeignKey(Department, on_delete=models.PROTECT, related_name="employees")
	position = models.ForeignKey(Position, on_delete=models.PROTECT, related_name="employees")
	employment_status = models.CharField(max_length=10, choices=EMPLOYMENT_STATUS_CHOICES, default="ACTIVE")
	hire_date = models.DateField(null=True, blank=True)

	sss_number = models.CharField(max_length=50, blank=True)
	philhealth_number = models.CharField(max_length=50, blank=True)
	pagibig_number = models.CharField(max_length=50, blank=True)
	tin_number = models.CharField(max_length=50, blank=True)

	def __str__(self) -> str:
		return f"{self.employee_id} - {self.first_name} {self.last_name}"


class Attendance(models.Model):
	employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name="attendances")
	date = models.DateField()
	status = models.CharField(max_length=20, default="PRESENT")

	def __str__(self) -> str:
		return f"{self.employee} - {self.date} ({self.status})"


class Overtime(models.Model):
	employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name="overtimes")
	date = models.DateField()
	hours = models.DecimalField(max_digits=5, decimal_places=2, default=0)

	def __str__(self) -> str:
		return f"{self.employee} - {self.date} ({self.hours}h)"


class LeaveType(models.Model):
	name = models.CharField(max_length=100)

	def __str__(self) -> str:
		return self.name


class LeaveRequest(models.Model):
	STATUS_CHOICES = [("PENDING", "Pending"), ("APPROVED", "Approved"), ("DENIED", "Denied")]

	employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name="leave_requests")
	leave_type = models.ForeignKey(LeaveType, on_delete=models.PROTECT)
	start_date = models.DateField()
	end_date = models.DateField()
	status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="PENDING")

	def __str__(self) -> str:
		return f"{self.employee} - {self.leave_type} ({self.start_date} to {self.end_date})"

