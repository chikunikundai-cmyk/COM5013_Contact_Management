

import unittest
import tempfile
from pathlib import Path

from contact import Contact
from contact_manager import ContactManager


class TestContactManagement(unittest.TestCase):

    def setUp(self):
        """Creates a temporary storage file for each test."""
        self.temp_dir = tempfile.TemporaryDirectory()
        self.manager = ContactManager.__new__(ContactManager)
        self.manager.contacts = {}
        self.manager.file_path = Path(self.temp_dir.name) / "contacts.json"

    def tearDown(self):
        self.temp_dir.cleanup()

    def create_contact(self, contact_id=1001):
        return Contact(
            contact_id,
            "John",
            "Smith",
            "07123456789",
            "john@example.com",
            "10 High Street"
        )

    def test_add_contact(self):
        contact = self.create_contact()

        result = self.manager.add_contact(contact)

        self.assertTrue(result)
        self.assertIn(1001, self.manager.contacts)

    def test_duplicate_contact_id(self):
        contact = self.create_contact()

        self.manager.add_contact(contact)
        result = self.manager.add_contact(contact)

        self.assertFalse(result)
        self.assertEqual(len(self.manager.contacts), 1)

    def test_delete_contact(self):
        contact = self.create_contact()
        self.manager.contacts[contact.contact_id] = contact

        result = self.manager.delete_contact(1001)

        self.assertTrue(result)
        self.assertNotIn(1001, self.manager.contacts)

        # Create a new manager to simulate restarting the application
        new_manager = ContactManager.__new__(ContactManager)
        new_manager.contacts = {}
        new_manager.file_path = self.manager.file_path
        new_manager.load_contacts()

        # Confirm the deleted contact is not restored
        self.assertNotIn(1001, new_manager.contacts)


    def test_search_contact(self):
        contact = self.create_contact()
        self.manager.contacts[contact.contact_id] = contact

        result = self.manager.search_contact_by_id(1001)

        self.assertEqual(result.first_name, "John")

    def test_empty_contact_manager(self):
        self.assertEqual(len(self.manager.contacts), 0)

        self.manager.display_all_contacts()

    def test_invalid_contact_id(self):
        with self.assertRaises(ValueError):
            Contact(
                0,
                "John",
                "Smith",
                "07123456789",
                "john@example.com",
                "10 High Street"
            )

    def test_json_save_and_load(self):
        contact = self.create_contact()
        self.manager.contacts[contact.contact_id] = contact

        self.manager.save_contacts()

        new_manager = ContactManager.__new__(ContactManager)
        new_manager.contacts = {}
        new_manager.file_path = self.manager.file_path
        new_manager.load_contacts()

        self.assertIn(1001, new_manager.contacts)
        self.assertEqual(
            new_manager.contacts[1001].first_name,
            "John"
        )
    
    def test_large_contact_id_save_and_load(self):
        large_id = 9223372036854775808
        contact = Contact(
            large_id,
            "Large",
            "Number",
            "07000000000",
            "large@example.com",
            "Test Address"
        )
        self.manager.contacts[large_id] = contact
        self.manager.save_contacts()

        new_manager = ContactManager.__new__(ContactManager)
        new_manager.contacts = {}
        new_manager.file_path = self.manager.file_path
        new_manager.load_contacts()

        self.assertIn(large_id, new_manager.contacts)
        self.assertEqual(
            new_manager.contacts[large_id].contact_id,
            large_id
        )



if __name__ == "__main__":
    unittest.main()
