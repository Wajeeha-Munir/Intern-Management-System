from intern_profile import InternProfile
from task_assignment import TaskAssignment
from performance_management import PerformanceManagement
from notification_management import NotificationSystem
def main():
    # Initialize all sections
    intern_profile = InternProfile()
    task_assignment = TaskAssignment(intern_profile)
    performance_management = PerformanceManagement(task_assignment)
    notification_manager = NotificationSystem()
    
    while True:
        # Display Main Menu
        print("\n=== INTERN MANAGEMENT SYSTEM ===")
        print("\n== Main Menu ==")
        print("1. Manage Intern Profiles")
        print("2. Assign or Manage Tasks")
        print("3. Manage Performance and Feedback")
        print("4. Notification Management")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            # Submenu for Intern Profiles
            while True:
                print("\n=== Intern Profiles Menu ===")
                print("1. Add Intern")
                print("2. View Intern")
                print("3. Edit Intern")
                print("4. Delete Intern")
                print("5. List All Interns")
                print("6. Back to Main Menu")

                sub_choice = input("Enter your choice (1-6): ").strip()
                if sub_choice == "1":
                    intern_profile.add_intern()
                elif sub_choice == "2":
                    intern_profile.view_intern()
                elif sub_choice == "3":
                    intern_profile.edit_intern()
                elif sub_choice == "4":
                    intern_profile.delete_intern()
                elif sub_choice == "5":
                    intern_profile.list_interns()
                elif sub_choice == "6":
                    break
                else:
                    print("Invalid choice. Please try again.")

        elif choice == "2":
            # Submenu for Task Assignment
            while True:
                print("\n=== Task Assignment Menu ===")
                print("1. Assign Task")
                print("2. View Tasks")
                print("3. Edit Task")
                print("4. Delete Task")
                print("5. Back to Main Menu")

                sub_choice = input("Enter your choice (1-5): ").strip()
                if sub_choice == "1":
                    task_assignment.assign_task()
                elif sub_choice == "2":
                    task_assignment.view_tasks()
                elif sub_choice == "3":
                    task_assignment.edit_task()
                elif sub_choice == "4":
                    task_assignment.delete_task()
                elif sub_choice == "5":
                    break
                else:
                    print("Invalid choice. Please try again.")

        elif choice == "3":
            # Submenu for Performance Management
            while True:
                print("\n=== Performance Management Menu ===")
                print("1. Update Task Status")
                print("2. Provide Feedback")
                print("3. View Performance Reports")
                print("4. Back to Main Menu")

                sub_choice = input("Enter your choice (1-4): ").strip()
                if sub_choice == "1":
                    performance_management.update_task_status()
                elif sub_choice == "2":
                    performance_management.provide_feedback()
                elif sub_choice == "3":
                    performance_management.view_performance()
                elif sub_choice == "4":
                    break
                else:
                    print("Invalid choice. Please try again.")

        elif choice == "4":
           # Example usage
            if __name__ == "__main__":
                intern_profile = InternProfile()
                notification_manager = NotificationSystem()

            while True:
                print("\n=== Notification Menu ===")
                print("1. Add Notification")
                print("2. View All Notifications")
                print("3. Exit")

                choice = input("Enter your choice (1-4): ").strip()

                if choice == "1":
                    notification_manager.add_notification()
                elif choice == "2":
                    notification_manager.view_notifications()
                elif choice == "3":
                    print("Exiting Notification Menu.")
                    break
                else:   
                    print("Invalid choice. Please try again.")



        elif choice == "5":
            # Exit the program
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

# Run the main program
if __name__ == "__main__":
    main()
