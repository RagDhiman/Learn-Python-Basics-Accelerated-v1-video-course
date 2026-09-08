class Todo:

    def __init__(self, description):
        self.description = description
        self.completed_by = None  

if __name__ == "__main__":
    my_todo_one = Todo("Run this code!")

    print(my_todo_one.description)
