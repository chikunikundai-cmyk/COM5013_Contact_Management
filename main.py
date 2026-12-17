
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

    # Add contacts
    manager.add_contact(contact1)
    manager.add_contact(contact2)

    # Display all contacts
    print("\nALL CONTACTS")
    print("=" * 30)

    manager.display_all_contacts()


if __name__ == "__main__":
    main()


