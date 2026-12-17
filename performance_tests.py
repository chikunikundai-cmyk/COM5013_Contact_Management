import time
from contact import Contact
from contact_manager import ContactManager
from algorithms import merge_sort

def number_to_name(number):
    """Converts a number into letters for valid test names."""
    result = ""

    while number >= 0:
        result = chr(number % 26 + 65) + result
        number = number // 26 - 1

    return result

def test_large_datasets():

    dataset_sizes = [1000, 10000, 100000, 1000000]

    for size in dataset_sizes:

        print(f"\nTesting {size:,} contacts...")

        contacts = []

        # Generate test contacts
        for i in range(size):
            contact = Contact(
                i + 1,
                "Test",
                number_to_name(i),
                "07123456789",
                f"user{i}@example.com",
                "Test Road"
            )

            contacts.append(contact)

        print("Contacts generated.")

        # Test Merge Sort
        start_time = time.perf_counter()

        sorted_contacts = merge_sort(contacts)

        sort_time = time.perf_counter() - start_time

        # Check that sorting worked
        names = [contact.get_full_name().lower()
                 for contact in sorted_contacts]

        is_sorted = names == sorted(names)

        print(f"Merge Sort time: {sort_time:.4f} seconds")
        print(f"Sorting correct: {is_sorted}")

        # Test dictionary lookup
        contacts_by_id = {
            contact.contact_id: contact
            for contact in contacts
        }

        start_time = time.perf_counter()

        result = contacts_by_id.get(size)

        lookup_time = time.perf_counter() - start_time

        print(f"ID lookup time: {lookup_time:.8f} seconds")
        print(f"ID lookup successful: {result is not None}")

        del contacts_by_id
        del sorted_contacts
        del contacts
def test_large_integer():

    large_id = 9223372036854775808

    contact = Contact(
        large_id,
        "Large",
        "Number",
        "07123456789",
        "large@example.com",
        "Test Road"
    )

    print("\n64-bit integer test:")
    print("Contact ID:", contact.contact_id)
    print("Value exceeds signed 64-bit maximum:",
          contact.contact_id > 9223372036854775807)

if __name__ == "__main__":
    test_large_integer()
    test_large_datasets()
    