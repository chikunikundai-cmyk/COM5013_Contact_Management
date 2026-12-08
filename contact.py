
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
        self.contact_id = contact_id
        self.first_name = first_name
        self.last_name = last_name
        self.phone = phone
        self.email = email
        self.address = address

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
    