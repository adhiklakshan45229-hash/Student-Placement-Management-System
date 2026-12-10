"""Command-line interface for the Student Placement Management System."""
from pathlib import Path
import sqlite3
from placement.database import Database
from placement.services import PlacementService
from placement.models import Student, Company
from placement.seed import seed_demo

DB_FILE = Path(__file__).parent / "data" / "placement.db"

def print_rows(rows):
    if not rows:
        print("No records found.")
        return
    for row in rows:
        print(" | ".join(f"{key}: {row[key]}" for key in row.keys()))

def prompt_student():
    return Student(
        input("Register number: ").strip(),
        input("Student name: ").strip(),
        input("Department: ").strip(),
        int(input("Graduation year: ")),
        float(input("CGPA (0-10): ")),
        input("Email: ").strip()
    )

def prompt_company():
    return Company(
        input("Company name: ").strip(),
        input("Job role: ").strip(),
        float(input("Minimum CGPA: ")),
        input("Allowed departments (comma-separated): ").strip(),
        float(input("Package (LPA): ")),
        int(input("Number of openings: "))
    )

def main():
    service = PlacementService(Database(DB_FILE))
    while True:
        print("""
====== STUDENT PLACEMENT MANAGEMENT SYSTEM ======
1. Add student
2. View students
3. Add company
4. View companies
5. Check student eligibility
6. Apply student to company
7. Update application status
8. View applications
9. Placement summary
10. Load demo data
0. Exit
""")
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                print("Student added with ID:", service.add_student(prompt_student()))
            elif choice == "2":
                print_rows(service.list_students())
            elif choice == "3":
                print("Company added with ID:", service.add_company(prompt_company()))
            elif choice == "4":
                print_rows(service.list_companies())
            elif choice == "5":
                sid = int(input("Student ID: "))
                cid = int(input("Company ID: "))
                result = service.is_eligible(sid, cid)
                print("Eligible" if result["eligible"] else "Not eligible")
                if result["reasons"]:
                    print("Reasons:", "; ".join(result["reasons"]))
            elif choice == "6":
                sid = int(input("Student ID: "))
                cid = int(input("Company ID: "))
                print("Application created with ID:", service.apply(sid, cid))
            elif choice == "7":
                aid = int(input("Application ID: "))
                status = input("New status (Applied/Shortlisted/Selected/Rejected): ").strip().title()
                service.update_application_status(aid, status)
                print("Application status updated.")
            elif choice == "8":
                print_rows(service.list_applications())
            elif choice == "9":
                totals, departments = service.placement_summary()
                print("Application totals:", dict(totals))
                print("Department summary:")
                print_rows(departments)
            elif choice == "10":
                seed_demo(service)
                print("Demo data loaded.")
            elif choice == "0":
                print("Goodbye!")
                break
            else:
                print("Invalid option. Choose from the menu.")
        except (ValueError, LookupError, sqlite3.IntegrityError) as exc:
            print("Error:", exc)
        except Exception as exc:
            print("Unexpected error:", exc)

if __name__ == "__main__":
    main()
