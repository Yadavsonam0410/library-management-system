import unittest
from library import LibraryManagementSystem

class TestLibraryManagementSystem(unittest.TestCase):
    def setUp(self):
        self.root = Tk()
        self.app = LibraryManagementSystem(self.root)
        self.root.update_idletasks()

    def tearDown(self):
        self.root.destroy()

    def test_init_with_default_values(self):
        self.assertIsNotNone(self.app.root.title())
        self.assertEqual(self.app.root.geometry(), "1350x700+0+0")

    def test_member_var_type(self):
        self.assertIsInstance(self.app.member_var, StringVar)

    def test_prnno_var_type(self):
        self.assertIsInstance(self.app.prnno_var, StringVar)

    def test_id_var_type(self):
        self.assertIsInstance(self.app.id_var, StringVar)

    def test_firstname_var_type(self):
        self.assertIsInstance(self.app.firstname_var, StringVar)

    def test_lastname_var_type(self):
        self.assertIsInstance(self.app.lastname_var, StringVar)

    def test_address1_var_type(self):
        self.assertIsInstance(self.app.address1_var, StringVar)

    def test_address2_var_type(self):
        self.assertIsInstance(self.app.address2_var, StringVar)

    def test_postcode_var_type(self):
        self.assertIsInstance(self.app.postcode_var, StringVar)

    def test_mobileno_var_type(self):
        self.assertIsInstance(self.app.mobileno_var, StringVar)

    def test_bookid_var_type(self):
        self.assertIsInstance(self.app.bookid_var, StringVar)

    def test_booktitle_var_type(self):
        self.assertIsInstance(self.app.booktitle_var, StringVar)

    def test_author_var_type(self):
        self.assertIsInstance(self.app.author_var, StringVar)

    def test_dateborrowed_var_type(self):
        self.assertIsInstance(self.app.dateborrowed_var, StringVar)

    def test_datedue_var_type(self):
        self.assertIsInstance(self.app.datedue_var, StringVar)

    def test_daysonbook_var_type(self):
        self.assertIsInstance(self.app.daysonbook_var, StringVar)

    def test_latereturnfine_var_type(self):
        self.assertIsInstance(self.app.latereturnfine_var, StringVar)

    def test_dateoverdue_var_type(self):
        self.assertIsInstance(self.app.dateoverdue_var, StringVar)

    def test_actualprice_var_type(self):
        self.assertIsInstance(self.app.actualprice_var, StringVar)

if __name__ == "__main__":
    unittest.main()