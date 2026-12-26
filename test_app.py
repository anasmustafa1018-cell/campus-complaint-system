import os, tempfile, unittest
from app import app, init_db


class ComplaintTests(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        app.config.update(TESTING=True, DATABASE=os.path.join(self.folder.name, "t.db"))
        init_db()
        self.client = app.test_client()
        self.post("/register", username="ali", password="secret1")

    def tearDown(self):
        self.folder.cleanup()

    def post(self, url, **data):
        return self.client.post(url, data=data, follow_redirects=True)

    def submit(self, category="Internet", location="Lab 2", description="WiFi down"):
        self.post("/", username="ali", password="secret1")
        return self.post("/student", category=category, location=location, description=description)

    def test_submit_complaint(self):
        self.assertIn(b"Complaint submitted", self.submit().data)

    def test_admin_updates_status(self):
        self.submit()
        self.post("/", username="admin", password="admin123")
        page = self.post("/admin/update/1", status="Resolved")
        self.assertIn(b"Complaint #1 updated", page.data)
        self.assertIn(b"100.0%", page.data)

    def test_admin_filter_and_export_csv(self):
        self.submit(category="Internet", location="Lab 2", description="WiFi down")
        self.post("/student", category="Electricity", location="Room 5", description="Light broken")
        self.post("/", username="admin", password="admin123")
        filtered = self.client.get("/admin?category=Internet")
        self.assertIn(b"WiFi down", filtered.data)
        self.assertNotIn(b"Light broken", filtered.data)
        csv_resp = self.client.get("/admin/export?category=Internet")
        self.assertEqual(csv_resp.status_code, 200)
        self.assertIn(b"ID,Student,Category,Location,Description,Status,Created", csv_resp.data)
        self.assertIn(b"WiFi down", csv_resp.data)

    def test_student_isolation(self):
        self.submit(description="Ali secret issue")
        self.client.get("/logout")
        self.post("/register", username="sara", password="secret2")
        self.post("/", username="sara", password="secret2")
        page = self.client.get("/student")
        self.assertNotIn(b"Ali secret issue", page.data)

    def test_wrong_password_negative(self):
        page = self.post("/", username="ali", password="wrong")
        self.assertIn(b"Wrong username or password", page.data)

    def test_student_cannot_open_admin_negative(self):
        self.post("/", username="ali", password="secret1")
        self.assertEqual(self.client.get("/admin").status_code, 403)

    def test_duplicate_username_negative(self):
        page = self.post("/register", username="ali", password="secret1")
        self.assertIn(b"That username is already taken", page.data)

    def test_short_credentials_negative(self):
        page = self.post("/register", username="ab", password="123")
        self.assertIn(b"Username needs 3+ characters", page.data)

    def test_empty_complaint_negative(self):
        self.post("/", username="ali", password="secret1")
        page = self.post("/student", category="Internet", location="   ", description="No location")
        self.assertIn(b"Please fill in every field", page.data)

    def test_invalid_status_and_missing_id_negative(self):
        self.submit()
        self.post("/", username="admin", password="admin123")
        self.assertEqual(self.client.post("/admin/update/1", data={"status": "Deleted"}).status_code, 400)
        self.assertEqual(self.client.post("/admin/update/999", data={"status": "Resolved"}).status_code, 404)

    def test_unauthenticated_redirects_to_login_negative(self):
        resp = self.client.get("/student", follow_redirects=False)
        self.assertEqual(resp.status_code, 302)
        self.assertIn("/", resp.headers["Location"])


    def test_role_selection_screen_and_mismatch_negative(self):
        home = self.client.get("/")
        self.assertIn(b"Select Your Role", home.data)
        self.assertIn(b"Student", home.data)
        self.assertIn(b"Administrator", home.data)
        admin_login = self.client.get("/?role=admin")
        self.assertIn(b"Administrator Log in", admin_login.data)
        mismatch = self.post("/", username="ali", password="secret1", role="admin")
        self.assertIn(b"not registered as admin", mismatch.data)


if __name__ == "__main__":
    unittest.main()
