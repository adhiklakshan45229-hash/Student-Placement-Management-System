import tempfile
import unittest
from pathlib import Path
from placement.database import Database
from placement.models import Student, Company
from placement.services import PlacementService

class PlacementSystemTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.service = PlacementService(Database(Path(self.temp.name) / "test.db"))
        self.student_id = self.service.add_student(
            Student("REG001", "Test Student", "Mechatronics", 2027, 8.0, "test@example.com")
        )
        self.company_id = self.service.add_company(
            Company("Example Tech", "Python Developer", 7.0,
                    "Mechatronics, Computer Science", 6.75, 2)
        )

    def tearDown(self):
        self.temp.cleanup()

    def test_eligible_student_can_apply(self):
        application_id = self.service.apply(self.student_id, self.company_id)
        self.assertGreater(application_id, 0)

    def test_low_cgpa_is_not_eligible(self):
        company_id = self.service.add_company(
            Company("High CGPA Co", "Analyst", 9.0, "Mechatronics", 8.0, 1)
        )
        result = self.service.is_eligible(self.student_id, company_id)
        self.assertFalse(result["eligible"])

    def test_duplicate_application_is_rejected(self):
        self.service.apply(self.student_id, self.company_id)
        with self.assertRaises(Exception):
            self.service.apply(self.student_id, self.company_id)

    def test_application_status_update(self):
        app_id = self.service.apply(self.student_id, self.company_id)
        self.service.update_application_status(app_id, "Selected")
        self.assertEqual(self.service.list_applications()[0]["status"], "Selected")

if __name__ == "__main__":
    unittest.main()
