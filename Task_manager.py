import json

# ---------------- TASK CLASS ----------------
class Task:
    def __init__(self, title, description, due_date, status, priority):
        if not title or not description or not due_date:
            raise ValueError("Missing required fields")

        if status not in ["pending", "completed"]:
            raise ValueError("Invalid status")

        if priority not in ["low", "medium", "high"]:
            raise ValueError("Invalid priority")

        self.title = title
        self.description = description
        self.due_date = due_date
        self.status = status
        self.priority = priority

    def update(self, status=None, priority=None):
        if status:
            if status not in ["pending", "completed"]:
                raise ValueError("Invalid status")
            self.status = status

        if priority:
            if priority not in ["low", "medium", "high"]:
                raise ValueError("Invalid priority")
            self.priority = priority

    def display(self):
        return f"{self.title} | {self.description} | {self.due_date} | {self.status} | {self.priority}"

    def to_dict(self):
        return self.__dict__


# ---------------- TASK MANAGER ----------------
class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def delete_task(self, title):
        for task in self.tasks:
            if task.title == title:
                self.tasks.remove(task)
                return
        raise ValueError("Task not found")

    def update_task(self, title, status=None, priority=None):
        for task in self.tasks:
            if task.title == title:
                task.update(status, priority)
                return
        raise ValueError("Task not found")

    def view_tasks(self, status=None, priority=None):
        result = self.tasks
        if status:
            result = [t for t in result if t.status == status]
        if priority:
            result = [t for t in result if t.priority == priority]
        return result

    def save_to_file(self, filename="tasks.json"):
        with open(filename, "w") as f:
            json.dump([t.to_dict() for t in self.tasks], f)

    def load_from_file(self, filename="tasks.json"):
        try:
            with open(filename, "r") as f:
                data = json.load(f)
                self.tasks = [Task(**t) for t in data]
        except:
            self.tasks = []


# ---------------- CLI ----------------
def main():
    tm = TaskManager()
    tm.load_from_file()

    while True:
        print("\n1.Add Task\n2.View Tasks\n3.Update Task\n4.Delete Task\n5.Exit")
        choice = input("Enter choice: ")

        try:
            if choice == "1":
                t = input("Title: ")
                d = input("Description: ")
                due = input("Due Date: ")
                s = input("Status (pending/completed): ")
                p = input("Priority (low/medium/high): ")

                task = Task(t, d, due, s, p)
                tm.add_task(task)
                print("Task added")

            elif choice == "2":
                tasks = tm.view_tasks()
                for t in tasks:
                    print(t.display())

            elif choice == "3":
                title = input("Enter title: ")
                s = input("New Status: ")
                p = input("New Priority: ")
                tm.update_task(title, s, p)
                print("Task updated")

            elif choice == "4":
                title = input("Enter title: ")
                tm.delete_task(title)
                print("Task deleted")

            elif choice == "5":
                tm.save_to_file()
                print("Data saved. Exiting...")
                break

        except Exception as e:
            print("Error:", e)


# Run program
if __name__ == "__main__":
    main()