
from contact import Contact
from contact_manager import ContactManager


def main():
    # Create the contact manager
    manager = ContactManager()

    # Create sample contacts
    contact1 = Contact(
        1001,
        "John",
        "Smith",
        "07123456789",
        "john@example.com",
        "10 High Street"
    )

    contact2 = Contact(
        1002,
        "Sarah",
        "Jones",
        "07987654321",
        "sarah@example.com",
        "25 Green Road"
    )

    manager.display_all_contacts()
    manager.display_sorted_contacts()
    
    # Add contacts
    manager.add_contact(contact1)
    manager.add_contact(contact2)

    # Display all contacts
    print("\nALL CONTACTS")
    print("=" * 30)

    manager.display_all_contacts()
        # Search for a contact by ID
    print("\nSEARCH BY ID")
    result = manager.search_contact_by_id(1001)

    if result:
        print(result.display_contact())
    else:
        print("Contact not found.")


 
    # Update John's phone number
    print("\nUPDATE CONTACT")
    manager.update_contact(
        1001,
        phone="07000000000"
    )

    # Display updated contact
    updated_contact = manager.search_contact_by_id(1001)

    if updated_contact:
        print(updated_contact.display_contact())

    # Delete Sarah's contact
    print("\nDELETE CONTACT")
    manager.delete_contact(1002)

    # Display all remaining contacts
    print("\nREMAINING CONTACTS")
    manager.display_all_contacts()

  
if __name__ == "__main__":
    main()


