import unittest
from tkinter import Tk
from library import LibraryManagementSystem

class TestLibraryManagementSystem(unittest.TestCase):
    def setUp(self):
        self.root = Tk()
        self.root.withdraw()  # Hide main window
        self.library_system = LibraryManagementSystem(self.root)

    def tearDown(self):
        del self.library_system
        self.root.destroy()

    def test_initialization(self):
        # Test variables
        self.assertIsInstance(self.library_system.member_var, StringVar)
        self.assertIsInstance(self.library_system.prnno_var, StringVar)
        self.assertIsInstance(self.library_system.id_var, StringVar)
        self.assertIsInstance(self.library_system.firstname_var, StringVar)
        self.assertIsInstance(self.library_system.lastname_var, StringVar)
        self.assertIsInstance(self.library_system.address1_var, StringVar)
        self.assertIsInstance(self.library_system.address2_var, StringVar)
        self.assertIsInstance(self.library_system.postcode_var, StringVar)
        self.assertIsInstance(self.library_system.mobileno_var, StringVar)
        self.assertIsInstance(self.library_system.bookid_var, StringVar)
        self.assertIsInstance(self.library_system.booktitle_var, StringVar)
        self.assertIsInstance(self.library_system.author_var, StringVar)
        self.assertIsInstance(self.library_system.dateborrowed_var, StringVar)
        self.assertIsInstance(self.library_system.datedue_var, StringVar)
        self.assertIsInstance(self.library_system.daysonbook_var, StringVar)
        self.assertIsInstance(self.library_system.latereturnfine_var, StringVar)
        self.assertIsInstance(self.library_system.dateoverdue_var, StringVar)
        self.assertIsInstance(self.library_system.actualprice_var, StringVar)

        # Test widgets
        self.assertTrue(hasattr(self.library_system, 'lbltitle'))
        self.assertTrue(isinstance(self.library_system.lbltitle, Label))
        self.assertEqual(self.library_system.lbltitle['text'], "Library Management System")
        
        self.assertTrue(hasattr(self.library_system, 'frame'))
        self.assertTrue(isinstance(self.library_system.frame, Frame))

        self.assertTrue(hasattr(self.library_system, 'DataFrameLeft'))
        self.assertTrue(isinstance(self.library_system.DataFrameLeft, LabelFrame))
        self.assertEqual(self.library_system.DataFrameLeft['text'], "Library Membership Information")

        self.assertTrue(hasattr(self.library_system, 'lblMember'))
        self.assertTrue(isinstance(self.library_system.lblMember, Label))
        self.assertEqual(self.library_system.lblMember['text'], "Member Type")

        self.assertTrue(hasattr(self.library_system, 'comboMember'))
        self.assertTrue(isinstance(self.library_system.comboMember, ttk.Combobox))

if __name__ == "__main__":
    unittest.main()