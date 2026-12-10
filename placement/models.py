"""Domain models and validation."""
from dataclasses import dataclass

@dataclass
class Student:
    register_no: str
    name: str
    department: str
    graduation_year: int
    cgpa: float
    email: str

    def validate(self):
        if not all(str(value).strip() for value in (
            self.register_no, self.name, self.department, self.email
        )):
            raise ValueError("Student fields cannot be empty.")
        if not 0 <= float(self.cgpa) <= 10:
            raise ValueError("CGPA must be between 0 and 10.")
        if "@" not in self.email:
            raise ValueError("Enter a valid email address.")
        if int(self.graduation_year) < 2000:
            raise ValueError("Graduation year must be 2000 or later.")

@dataclass
class Company:
    name: str
    role: str
    minimum_cgpa: float
    allowed_departments: str
    package_lpa: float
    openings: int

    def validate(self):
        if not all(str(value).strip() for value in (
            self.name, self.role, self.allowed_departments
        )):
            raise ValueError("Company fields cannot be empty.")
        if not 0 <= float(self.minimum_cgpa) <= 10:
            raise ValueError("Minimum CGPA must be between 0 and 10.")
        if float(self.package_lpa) < 0 or int(self.openings) <= 0:
            raise ValueError("Package cannot be negative and openings must be positive.")
