import json
from pathlib import Path
from contact import Contact
from algorithms import merge_sort

class ContactManager:
    """
    Manages the storage and organisation of contacts.
    """

    def __init__(self):
        self.contacts = {}
        self.file_path = Path(__file__).with_name("contacts.json")
        self.load_contacts()
    
    def update_contact(
        self,
        contact_id,
        first_name=None,
        last_name=None,
        phone=None,
        email=None,
        address=None
    ):
        """Updates an existing contact."""

        contact = self.contacts.get(contact_id)

        if contact is None:
            print("Contact not found.")
            return False

        if first_name is not None:
            contact.first_name = first_name

        if last_name is not None:
            contact.last_name = last_name

        if phone is not None:
            contact.phone = phone

        if email is not None:
            contact.email = email

        if address is not None:
            contact.address = address

        print("Contact updated successfully.")
        self.save_contacts()
        return True

    def delete_contact(self, contact_id):
        # Delete code goes here
        pass

    def add_contact(self, contact):
        """
        Adds a contact if its ID does not already exist.
        """
        if contact.contact_id in self.contacts:
            print("Error: A contact with this ID already exists.")
            return False

        self.contacts[contact.contact_id] = contact
        self.save_contacts()
        print("Contact added successfully.")
        return True

    def display_all_contacts(self):
        """
        Displays all stored contacts.
        """
        if not self.contacts:
            print("No contacts found.")
            return

        for contact in self.contacts.values():
            print(contact.display_contact())
            print("-" * 30)
    
    def search_contact_by_id(self, contact_id):
        """
        Searches for a contact using its unique ID.
        """
        return self.contacts.get(contact_id)

    def search_contacts_by_name(self, name):
        """
        Searches for contacts by first or last name.
        Uses linear search.
        """
        results = []

        for contact in self.contacts.values():
            full_name = contact.get_full_name().lower()

            if name.lower() in full_name:
                results.append(contact)

        return results
    

    def delete_contact(self, contact_id):
        """Deletes a contact using its unique ID."""

        if contact_id not in self.contacts:
            print("Contact not found.")
            return False

        del self.contacts[contact_id]
        self.save_contacts()

        print("Contact deleted successfully.")
        return True
    

    def display_sorted_contacts(self):
        """Displays contacts in alphabetical order."""

        if not self.contacts:
            print("No contacts available to sort.")
            return

        sorted_contacts = merge_sort(
            list(self.contacts.values())
        )

        print("\nCONTACTS SORTED ALPHABETICALLY")

        for contact in sorted_contacts:
            print(contact.display_contact())
            print("-" * 30)

    def save_contacts(self):
        """Saves all contacts to a JSON file."""

        data = []

        for contact in self.contacts.values():
            data.append({
                "contact_id": contact.contact_id,
                "first_name": contact.first_name,
                "last_name": contact.last_name,
                "phone": contact.phone,
                "email": contact.email,
                "address": contact.address
            })

        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

        print("Contacts saved successfully.")

    def load_contacts(self):
        """Loads contacts from the JSON file."""

        if not self.file_path.exists():
            return

        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                data = json.load(file)

            for item in data:
                contact = Contact(
                    item["contact_id"],
                    item["first_name"],
                    item["last_name"],
                    item["phone"],
                    item["email"],
                    item["address"]
                )

                self.contacts[contact.contact_id] = contact

            print("Contacts loaded successfully.")

        except (json.JSONDecodeError, KeyError, ValueError, TypeError) as error:
            print("Error loading contacts:", error)
     