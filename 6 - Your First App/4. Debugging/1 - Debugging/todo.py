class Todo:

    def __init__(self, description):
        self.description = description
        self.completed_by = None

    def complete_todo(self, completed_by):
        if completed_by == "":
            raise ValueError("Completed by not provided!")
        self.completed_by = completed_by   


if __name__ == "__main__":
    my_todo_one = Todo("Run this code!")
    my_todo_two = Todo("Release this code!")

    print(my_todo_one.description)
    print(my_todo_two.description)