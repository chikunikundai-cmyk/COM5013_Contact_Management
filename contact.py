import re

class Contact:
    """
    Represents an individual contact.
    """

    
    def __init__(
        self,
        contact_id,
        first_name,
        last_name,
        phone,
        email,
        address
    ):
        # Validate contact ID
        if (
            not isinstance(contact_id, int)
            or isinstance(contact_id, bool)
            or contact_id <= 0
        ):
            raise ValueError("Contact ID must be a positive integer.")

        # Validate first and last names
        for name in (first_name, last_name):
            if (
                not isinstance(name, str)
                or not name.strip()
                or not any(char.isalpha() for char in name)
                or not all(
                    char.isalpha() or char in " -'"
                    for char in name
                )
            ):
                raise ValueError("Names must contain valid letters.")

        # Validate phone number
        if not isinstance(phone, str):
            raise ValueError("Phone number must be text.")

        phone = phone.strip()

        if not re.fullmatch(r"\+?[0-9][0-9 -]{5,18}[0-9]", phone):
            raise ValueError("Please enter a valid phone number.")

        # Validate email address
        if (
            not isinstance(email, str)
            or not re.fullmatch(
                r"[^@\s]+@[^@\s]+\.[^@\s]+",
                email.strip()
            )
        ):
            raise ValueError("Please enter a valid email address.")

        # Validate address
        if not isinstance(address, str) or not address.strip():
            raise ValueError("Address cannot be empty.")

        # Store validated information
        self.contact_id = contact_id
        self.first_name = first_name.strip()
        self.last_name = last_name.strip()
        self.phone = phone
        self.email = email.strip()
        self.address = address.strip()

    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"

    def display_contact(self):
        return (
            f"ID: {self.contact_id}\n"
            f"Name: {self.get_full_name()}\n"
            f"Phone: {self.phone}\n"
            f"Email: {self.email}\n"
            f"Address: {self.address}"
        )

if __name__ == "__main__":

    person = Contact(
        1001,
        "John",
        "Smith",
        "07123456789",
        "john@example.com",
        "10 High Street"
    )

    print(person.display_contact())
    

if __name__ == "__main__":

    test_cases = [
        (1003, "", "Smith", "07123456789",
         "john@example.com", "10 High Street"),

        (1004, "John", "Smith", "abc123",
         "john@example.com", "10 High Street"),

        (1005, "John", "Smith", "07123456789",
         "invalid-email", "10 High Street"),

        (1006, "John", "Smith", "07123456789",
         "john@example.com", "")
    ]

    for details in test_cases:
        try:
            Contact(*details)
            print("Test passed: Contact accepted.")
        except ValueError as error:
            print("Test passed: Invalid data rejected:", error)
