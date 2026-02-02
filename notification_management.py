class Notification:
    def __init__(self, intern_name, intern_email, message):
        self.intern_name = intern_name
        self.intern_email = intern_email
        self.message = message

    def __str__(self):
        return f"Notification for {self.intern_name} ({self.intern_email}): {self.message}"


class NotificationSystem:
    def __init__(self):
        self.notifications = []

    def add_notification(self):
        print("\n=== Add Notification ===")
        while True:
            intern_name = input("Enter Intern Name: ").strip()
            if not intern_name.isalpha():
                print("Error: Name must contain only alphabetic characters.")
            else:
                break
        intern_email = input("Enter Intern Email: ").strip()

        # Validate email format (simple validation)
        if "@" not in intern_email or "." not in intern_email:
            print("Error: Invalid email format. Please try again.")
            return

        # Get notification message
        notification_message = input("Enter Notification Message: ").strip()

        if notification_message:
            # Create notification and store it
            notification = Notification(intern_name, intern_email, notification_message)
            self.notifications.append(notification)
            print(f"Notification successfully added for {intern_name}!")
        else:
            print("Error: Notification message cannot be empty.")

    def view_notifications(self):
        if not self.notifications:
            print("No notifications available.")
        else:
            print("\n=== All Notifications ===")
            for notification in self.notifications:
                print(notification)


# Example usage
if __name__ == "__main__":
    notification_system = NotificationSystem()

    while True:
        print("\n=== Notification Menu ===")
        print("1. Add Notification")
        print("2. View All Notifications")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            notification_system.add_notification()
        elif choice == "2":
            notification_system.view_notifications()
        elif choice == "3":
            print("Exiting Notification Menu.")
            break
        else:
            print("Invalid choice. Please try again.")
