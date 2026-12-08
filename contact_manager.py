
class ContactManager:
    """
    Manages the storage and organisation of contacts.
    """

    def __init__(self):
        # Dictionary stores contacts using their unique ID.
        self.contacts = {}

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

        if not self.contacts:
            print("No contacts found.")
            return

        for contact in self.contacts.values():
            print(contact.display_contact())
            print("-" * 30)
