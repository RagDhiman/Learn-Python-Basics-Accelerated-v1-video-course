from todo import Todo

def view_todos(todo_list):
    if not todo_list: print("No to-dos!")
    for index, todo_item in enumerate(todo_list):
        print(f"Id: {index} - To-do: {todo_item.description} - Completed-by: {todo_item.completed_by}")

def add_todo(todo_list):
    description = input("Enter the to-do description: ")
    new_todo = Todo(description)
    todo_list.append(new_todo)
    print("To-do added!")

if __name__ == "__main__":
    my_todo_one = Todo("Run this code!")
    my_todo_two = Todo("Release this code!")
    my_todo_list = [my_todo_one, my_todo_two]
    add_todo(my_todo_list)
    view_todos(my_todo_list)