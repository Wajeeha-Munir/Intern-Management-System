class InternProfile:
    def __init__(self):
        """Initialize the intern profiles dictionary."""
        self.interns = {}  # Using a dictionary instead of a list

    def add_intern(self):
        """Add a new intern profile."""
        print("\n=== Add New Intern ===")
        intern_id = input("Enter Intern ID (unique): ").strip()
        if intern_id in self.interns:
            print("Error: Intern ID already exists!")
            return

        while True:
            name = input("Enter Intern Name: ").strip()
            if not name.isalpha():
                print("Error: Name must contain only alphabetic characters.")
            else:
                break

        while True:       
            email = input("Enter Intern Email: ").strip()
            if "@" not in email or "." not in email:
                print("Error: Invalid email format.")
            else:
                break

        while True:
            contact = input("Enter Contact Number: ").strip()
            if not contact.isdigit() or len(contact) != 11:
                print("Error: Contact number must be exactly 11 digits.")
            else:
                break
    
        while True:
            education = input("Enter Education Details: ").strip()
            if not education.isalpha():
                print("Error: Education details must contain only alphabetic characters.")
            else:
                break

        while True:
            skills = input("Enter skills (comma-separated): ").strip()
            if not all(skill.strip().isalpha() for skill in skills.split(',')):
                print("Invalid input. Skills should be comma-separated and contain only alphabets.")
            else:
                break

        self.interns[intern_id] = {
            "Name": name,
            "Email": email,
            "Contact": contact,
            "Education": education,
            "Skills": [skill.strip() for skill in skills.split(',')]
        }
        print(f"Intern profile for {name} added successfully!")

    def view_intern(self):
        """View details of a specific intern."""
        intern_id = input("Enter Intern ID to view: ").strip()
        if intern_id not in self.interns:
            print("Error: Intern not found!")
            return

        print("\n=== Intern Details ===")
        details = self.interns[intern_id]
        for key, value in details.items():
            print(f"{key}: {value}")

    def edit_intern(self):
        """Edit an existing intern profile."""
        intern_id = input("Enter Intern ID to edit: ").strip()
        if intern_id not in self.interns:
            print("Error: Intern not found!")
            return

        print("\n=== Edit Intern Profile ===")
        print("1. Edit Name")
        print("2. Edit Email")
        print("3. Edit Contact")
        print("4. Edit Education")
        print("5. Edit Skills")
        choice = input("Enter the number of the field to edit: ").strip()

        if choice == "1":
            new_name = input("Enter New Name: ").strip()
            if not new_name.replace(" ", "").isalpha():
                print("Error: Name must contain only alphabetic characters.")
                return
            self.interns[intern_id]["Name"] = new_name
        elif choice == "2":
            new_email = input("Enter New Email: ").strip()
            if "@" not in new_email or "." not in new_email:
                print("Error: Invalid email format.")
                return
            self.interns[intern_id]["Email"] = new_email
        elif choice == "3":
            new_contact = input("Enter New Contact Number: ").strip()
            if not new_contact.isdigit() or len(new_contact) != 12:
                print("Error: Contact number must be exactly 12 digits.")
                return
            self.interns[intern_id]["Contact"] = new_contact
        elif choice == "4":
            new_education = input("Enter New Education Details: ").strip()
            self.interns[intern_id]["Education"] = new_education
        elif choice == "5":
            new_skills = input("Enter New Skills (comma-separated): ").strip().split(",")
            if not all(skill.strip().isalpha() for skill in new_skills):
                print("Invalid input. Skills should be comma-separated and contain only alphabets.")
                return
            self.interns[intern_id]["Skills"] = [skill.strip() for skill in new_skills]
        else:
            print("Error: Invalid choice!")
            return

        print("Intern profile updated successfully!")

    def delete_intern(self):
        """Delete an intern profile."""
        intern_id = input("Enter Intern ID to delete: ").strip()
        if intern_id not in self.interns:
            print("Error: Intern not found!")
            return

        del self.interns[intern_id]
        print("Intern profile deleted successfully!")

    def list_interns(self):
        """List all intern profiles."""
        if not self.interns:
            print("No interns available.")
            return

        print("\n=== All Intern Profiles ===")
        for intern_id, details in self.interns.items():
            print(f"\nIntern ID: {intern_id}")
            for key, value in details.items():
                print(f"  {key}: {value}")
