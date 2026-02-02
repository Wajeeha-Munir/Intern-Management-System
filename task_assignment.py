from intern_profile import InternProfile

class TaskAssignment:
    def __init__(self, intern_profile):
        """
        Initialize the TaskAssignment class.
        Takes an instance of InternProfile to interact with intern data.
        """
        self.tasks = {}  # Dictionary to store tasks by intern ID
        self.intern_profile = intern_profile

    def assign_task(self):
        """Assign a new task to an intern."""
        print("\n=== Assign Task ===")
        intern_id = input("Enter Intern ID: ").strip()
        if intern_id not in self.intern_profile.interns:
            print("Error: Intern not found. Please add the intern first.")
            return

        task_name = input("Enter Task Name: ").strip()
        due_date = input("Enter Due Date (YYYY-MM-DD): ").strip()
        status = "Pending"  # Default status

        if intern_id not in self.tasks:
            self.tasks[intern_id] = []

        task = {
            "Task Name": task_name,
            "Due Date": due_date,
            "Status": status,
        }
        self.tasks[intern_id].append(task)
        print(f"Task '{task_name}' assigned to Intern ID {intern_id} successfully!")

    def view_tasks(self):
        """View tasks assigned to interns."""
        print("\n=== View Tasks ===")
        intern_id = input("Enter Intern ID to view tasks (leave blank to view all): ").strip()
        
        if intern_id:
            # View tasks for a specific intern
            if intern_id not in self.tasks:
                print("Error: No tasks found for this intern.")
                return
            print(f"\nTasks for Intern ID {intern_id}:")
            for idx, task in enumerate(self.tasks[intern_id], start=1):
                print(f"{idx}. Task: {task['Task Name']}, Due Date: {task['Due Date']}, Status: {task['Status']}")
        else:
            # View all tasks
            if not self.tasks:
                print("No tasks assigned yet.")
                return
            print("\nAll Assigned Tasks:")
            for intern_id, task_list in self.tasks.items():
                print(f"\nIntern ID: {intern_id}")
                for idx, task in enumerate(task_list, start=1):
                    print(f"  {idx}. Task: {task['Task Name']}, Due Date: {task['Due Date']}, Status: {task['Status']}")

    def edit_task(self):
        """Edit an assigned task."""
        print("\n=== Edit Task ===")
        intern_id = input("Enter Intern ID: ").strip()
        if intern_id not in self.tasks:
            print("Error: No tasks found for this intern.")
            return

        print("\nTasks:")
        for idx, task in enumerate(self.tasks[intern_id], start=1):
            print(f"{idx}. Task: {task['Task Name']}, Due Date: {task['Due Date']}, Status: {task['Status']}")

        try:
            task_num = int(input("Enter the task number to edit: ")) - 1
            if 0 <= task_num < len(self.tasks[intern_id]):
                task = self.tasks[intern_id][task_num]
                print(f"Editing Task: {task['Task Name']}")
                new_task_name = input("Enter New Task Name (leave blank to keep unchanged): ").strip()
                new_due_date = input("Enter New Due Date (YYYY-MM-DD, leave blank to keep unchanged): ").strip()
                new_status = input("Enter New Status (Pending/In Progress/Completed, leave blank to keep unchanged): ").strip()

                if new_task_name:
                    task["Task Name"] = new_task_name
                if new_due_date:
                    task["Due Date"] = new_due_date
                if new_status:
                    task["Status"] = new_status
                print("Task updated successfully!")
            else:
                print("Error: Invalid task number.")
        except ValueError:
            print("Error: Please enter a valid number.")

    def delete_task(self):
        """Delete a task assigned to an intern."""
        print("\n=== Delete Task ===")
        intern_id = input("Enter Intern ID: ").strip()
        if intern_id not in self.tasks:
            print("Error: No tasks found for this intern.")
            return

        print("\nTasks:")
        for idx, task in enumerate(self.tasks[intern_id], start=1):
            print(f"{idx}. Task: {task['Task Name']}, Due Date: {task['Due Date']}, Status: {task['Status']}")

        try:
            task_num = int(input("Enter the task number to delete: ")) - 1
            if 0 <= task_num < len(self.tasks[intern_id]):
                removed_task = self.tasks[intern_id].pop(task_num)
                print(f"Task '{removed_task['Task Name']}' deleted successfully!")
                if not self.tasks[intern_id]:
                    del self.tasks[intern_id]  # Remove intern ID if no tasks remain
            else:
                print("Error: Invalid task number.")
        except ValueError:
            print("Error: Please enter a valid number.")

    def list_tasks(self):
        """List all tasks for debugging or overview."""
        return self.tasks
