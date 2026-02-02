from task_assignment import TaskAssignment

class PerformanceManagement:
    def __init__(self, task_assignment):
        """
        Initialize the PerformanceManagement class.
        Takes an instance of TaskAssignment to interact with task data.
        """
        self.task_assignment = task_assignment
        self.feedback = {}  # Store feedback for tasks by intern ID

    def update_task_status(self):
        """Update the status of a task assigned to an intern."""
        print("\n=== Update Task Status ===")
        tasks = self.task_assignment.list_tasks()
        if not tasks:
            print("No tasks available to update.")
            return

        intern_id = input("Enter Intern ID: ").strip()
        if intern_id not in tasks:
            print("Error: No tasks found for this intern.")
            return

        print(f"\nTasks for Intern ID {intern_id}:")
        for idx, task in enumerate(tasks[intern_id], start=1):
            print(f"{idx}. Task: {task['Task Name']}, Status: {task['Status']}")

        try:
            task_num = int(input("Enter the task number to update: ")) - 1
            if 0 <= task_num < len(tasks[intern_id]):
                new_status = input("Enter New Status (Pending/In Progress/Completed): ").strip()
                if new_status not in ["Pending", "In Progress", "Completed"]:
                    print("Error: Invalid status. Please enter Pending, In Progress, or Completed.")
                    return
                tasks[intern_id][task_num]["Status"] = new_status
                print(f"Task '{tasks[intern_id][task_num]['Task Name']}' updated to '{new_status}'.")
            else:
                print("Error: Invalid task number.")
        except ValueError:
            print("Error: Please enter a valid number.")

    def provide_feedback(self):
        """Provide feedback for an intern's task."""
        print("\n=== Provide Feedback ===")
        tasks = self.task_assignment.list_tasks()
        if not tasks:
            print("No tasks available to provide feedback.")
            return

        intern_id = input("Enter Intern ID: ").strip()
        if intern_id not in tasks:
            print("Error: No tasks found for this intern.")
            return

        print(f"\nTasks for Intern ID {intern_id}:")
        for idx, task in enumerate(tasks[intern_id], start=1):
            print(f"{idx}. Task: {task['Task Name']}, Status: {task['Status']}")

        try:
            task_num = int(input("Enter the task number to provide feedback for: ")) - 1
            if 0 <= task_num < len(tasks[intern_id]):
                feedback_text = input("Enter Feedback: ").strip()
                if not feedback_text:
                    print("Error: Feedback cannot be empty.")
                    return

                # Store feedback in the feedback dictionary
                if intern_id not in self.feedback:
                    self.feedback[intern_id] = {}
                task_name = tasks[intern_id][task_num]["Task Name"]
                self.feedback[intern_id][task_name] = feedback_text
                print(f"Feedback added for task '{task_name}': {feedback_text}")
            else:
                print("Error: Invalid task number.")
        except ValueError:
            print("Error: Please enter a valid number.")

    def view_performance(self):
        """View performance reports, including feedback and task statuses."""
        print("\n=== Performance Reports ===")
        tasks = self.task_assignment.list_tasks()
        if not tasks:
            print("No tasks available to generate performance reports.")
            return

        for intern_id, task_list in tasks.items():
            print(f"\nPerformance for Intern ID: {intern_id}")
            for task in task_list:
                task_name = task["Task Name"]
                feedback = self.feedback.get(intern_id, {}).get(task_name, "No feedback provided")
                print(f"  Task: {task_name}, Status: {task['Status']}, Feedback: {feedback}")

    def list_feedback(self):
        """List all feedback for debugging or overview."""
        return self.feedback
