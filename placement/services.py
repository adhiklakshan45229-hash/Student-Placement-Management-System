"""Business logic for student, company and placement operations."""
from .models import Student, Company

VALID_STATUSES = {"Applied", "Shortlisted", "Selected", "Rejected"}

class PlacementService:
    def __init__(self, database):
        self.db = database
        self.db.initialize()

    def add_student(self, student: Student):
        student.validate()
        return self.db.execute(
            """INSERT INTO students
               (register_no,name,department,graduation_year,cgpa,email)
               VALUES (?,?,?,?,?,?)""",
            (student.register_no.strip(), student.name.strip(),
             student.department.strip(), int(student.graduation_year),
             float(student.cgpa), student.email.strip().lower())
        )

    def list_students(self):
        return self.db.fetch_all("SELECT * FROM students ORDER BY name")

    def add_company(self, company: Company):
        company.validate()
        return self.db.execute(
            """INSERT INTO companies
               (name,role,minimum_cgpa,allowed_departments,package_lpa,openings)
               VALUES (?,?,?,?,?,?)""",
            (company.name.strip(), company.role.strip(),
             float(company.minimum_cgpa), company.allowed_departments.strip(),
             float(company.package_lpa), int(company.openings))
        )

    def list_companies(self):
        return self.db.fetch_all("SELECT * FROM companies ORDER BY name")

    def is_eligible(self, student_id, company_id):
        student = self.db.fetch_one("SELECT * FROM students WHERE id=?", (student_id,))
        company = self.db.fetch_one("SELECT * FROM companies WHERE id=?", (company_id,))
        if student is None or company is None:
            raise LookupError("Student or company was not found.")
        departments = {
            item.strip().casefold()
            for item in company["allowed_departments"].split(",")
        }
        reasons = []
        if student["cgpa"] < company["minimum_cgpa"]:
            reasons.append(f"CGPA below required {company['minimum_cgpa']:.2f}")
        if student["department"].casefold() not in departments:
            reasons.append("Department is not eligible")
        return {"eligible": not reasons, "reasons": reasons}

    def apply(self, student_id, company_id):
        result = self.is_eligible(student_id, company_id)
        if not result["eligible"]:
            raise ValueError("Student is not eligible: " + "; ".join(result["reasons"]))
        return self.db.execute(
            "INSERT INTO applications (student_id,company_id) VALUES (?,?)",
            (student_id, company_id)
        )

    def update_application_status(self, application_id, status):
        if status not in VALID_STATUSES:
            raise ValueError(f"Status must be one of: {', '.join(sorted(VALID_STATUSES))}")
        updated = self.db.execute(
            "UPDATE applications SET status=? WHERE id=?",
            (status, application_id)
        )
        # sqlite lastrowid is not an update count; verify existence explicitly.
        row = self.db.fetch_one("SELECT id FROM applications WHERE id=?", (application_id,))
        if row is None:
            raise LookupError("Application was not found.")
        return True

    def list_applications(self):
        return self.db.fetch_all("""
            SELECT a.id, s.register_no, s.name AS student, s.department,
                   c.name AS company, c.role, c.package_lpa, a.status, a.applied_on
            FROM applications a
            JOIN students s ON s.id=a.student_id
            JOIN companies c ON c.id=a.company_id
            ORDER BY a.applied_on DESC, a.id DESC
        """)

    def placement_summary(self):
        totals = self.db.fetch_one("""
            SELECT COUNT(*) AS total_applications,
                   SUM(CASE WHEN status='Selected' THEN 1 ELSE 0 END) AS selected,
                   SUM(CASE WHEN status='Shortlisted' THEN 1 ELSE 0 END) AS shortlisted
            FROM applications
        """)
        by_department = self.db.fetch_all("""
            SELECT s.department,
                   COUNT(DISTINCT s.id) AS applicants,
                   COUNT(CASE WHEN a.status='Selected' THEN 1 END) AS selections
            FROM students s
            LEFT JOIN applications a ON a.student_id=s.id
            GROUP BY s.department ORDER BY selections DESC, s.department
        """)
        return totals, by_department
