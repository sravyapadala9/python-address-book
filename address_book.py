# Address Book

contacts = {}

while True:
    print("\n===== Address Book =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter Contact Name: ")
        phone = input("Enter Phone Number: ")
        email = input("Enter Email: ")

        contacts[name] = {
            "Phone": phone,
            "Email": email
        }

        print("Contact Added Successfully!")

    elif choice == "2":
        if not contacts:
            print("No Contacts Available.")
        else:
            print("\nContact List:")
            for name, details in contacts.items():
                print("--------------------------")
                print("Name :", name)
                print("Phone:", details["Phone"])
                print("Email:", details["Email"])

    elif choice == "3":
        name = input("Enter Contact Name: ")

        if name in contacts:
            print("\nContact Found")
            print("Phone:", contacts[name]["Phone"])
            print("Email:", contacts[name]["Email"])
        else:
            print("Contact Not Found.")

    elif choice == "4":
        name = input("Enter Contact Name to Update: ")

        if name in contacts:
            phone = input("Enter New Phone Number: ")
            email = input("Enter New Email: ")

            contacts[name]["Phone"] = phone
            contacts[name]["Email"] = email

            print("Contact Updated Successfully!")
        else:
            print("Contact Not Found.")

    elif choice == "5":
        name = input("Enter Contact Name to Delete: ")

        if name in contacts:
            del contacts[name]
            print("Contact Deleted Successfully!")
        else:
            print("Contact Not Found.")

    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")