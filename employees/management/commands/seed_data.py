from django.core.management.base import BaseCommand
from employees.models import Employee
from department.models import Department
from attendance.models import Attendance
from performance.models import Performance
from faker import Faker
import random
from datetime import timedelta, date

class Command(BaseCommand):
    help = 'Seed the database with fake employee, department, attendance, and performance data.'

    def handle(self, *args, **kwargs):
        fake = Faker()
        # Create Departments
        departments = []
        for dept_name in ['HR', 'Engineering', 'Sales', 'Marketing', 'Finance']:
            dept, _ = Department.objects.get_or_create(name=dept_name)
            departments.append(dept)
        # Create Employees
        employees = []
        for _ in range(50):
            emp = Employee.objects.create(
                name=fake.name(),
                email=fake.unique.email(),
                phone_number=fake.phone_number()[:15],
                address=fake.address(),
                date_of_joining=fake.date_between(start_date='-5y', end_date='today'),
                department=random.choice(departments)
            )
            employees.append(emp)
        # Create Attendance
        for emp in employees:
            for i in range(30):  # Last 30 days
                Attendance.objects.create(
                    employee=emp,
                    date=date.today() - timedelta(days=i),
                    status=random.choice(['Present', 'Absent', 'Late'])
                )
        # Create Performance
        for emp in employees:
            for i in range(5):  # 5 reviews
                Performance.objects.create(
                    employee=emp,
                    rating=random.randint(1, 5),
                    review_date=fake.date_between(start_date='-1y', end_date='today')
                )
        self.stdout.write(self.style.SUCCESS('Database seeded successfully!'))
