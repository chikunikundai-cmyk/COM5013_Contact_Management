from algorithms import merge_sort

class ContactManager:
    """
    Manages the storage and organisation of contacts.
    """

    def __init__(self):
        # Dictionary stores contacts using their unique ID.
        self.contacts = {}
    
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




