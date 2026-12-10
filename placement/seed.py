"""Insert a small demo dataset. Safe to run more than once."""
import sqlite3
from .models import Student, Company
from .services import PlacementService

def seed_demo(service: PlacementService):
    db = service.db
    demo_students = [
        Student("SKCET001", "Aarav Kumar", "Mechatronics", 2027, 8.1, "aarav@example.com"),
        Student("SKCET002", "Nila Raj", "Computer Science", 2027, 8.7, "nila@example.com"),
        Student("SKCET003", "Kavin S", "Mechanical", 2027, 7.2, "kavin@example.com"),
        Student("SKCET004", "Mira Das", "Electronics", 2027, 9.0, "mira@example.com"),
    ]
    demo_companies = [
        Company("TechNova", "Software Engineer", 7.5,
                "Computer Science, Mechatronics, Electronics", 6.75, 5),
        Company("AutoWorks", "Graduate Engineer Trainee", 7.0,
                "Mechatronics, Mechanical", 5.0, 3),
        Company("DataBridge", "Python Developer", 8.0,
                "Computer Science, Electronics", 8.0, 2),
    ]
    for student in demo_students:
        if not db.fetch_one("SELECT id FROM students WHERE register_no=?", (student.register_no,)):
            service.add_student(student)
    for company in demo_companies:
        if not db.fetch_one("SELECT id FROM companies WHERE name=?", (company.name,)):
            service.add_company(company)
