
def merge_sort(contacts):
    """
    Sorts contacts alphabetically by first name and last name.
    Uses the Merge Sort algorithm.
    """

    if len(contacts) <= 1:
        return contacts

    middle = len(contacts) // 2

    left_half = merge_sort(contacts[:middle])
    right_half = merge_sort(contacts[middle:])

    return merge(left_half, right_half)


def merge(left, right):
    """Combines two sorted lists into one sorted list."""

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):

        left_name = (
            left[i].first_name.lower(),
            left[i].last_name.lower()
        )

        right_name = (
            right[j].first_name.lower(),
            right[j].last_name.lower()
        )

        if left_name <= right_name:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result

if __name__ == "__main__":
    from contact import Contact

    contacts = [
        Contact(1, "Sarah", "Jones", "07123456789",
                "sarah@example.com", "London"),

        Contact(2, "John", "Smith", "07234567890",
                "john@example.com", "Manchester"),

        Contact(3, "Adam", "Brown", "07345678901",
                "adam@example.com", "Birmingham")
    ]

    sorted_contacts = merge_sort(contacts)

    print("CONTACTS SORTED ALPHABETICALLY")

    for contact in sorted_contacts:
        print(contact.get_full_name())

    