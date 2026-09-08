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

def complete_todo(todo_list):
    try:
         view_todos(todo_list)
         to_complete_index = int(input("Enter to-do Id to complete: "))
         completed_by = input("Please enter completed by: ")
         selected_todo = todo_list[to_complete_index]
         selected_todo.complete_todo(completed_by)
         print("To-do complete!")
    except (ValueError, IndexError):
        print("Please enter a valid value!")

if __name__ == "__main__":
    my_todo_one = Todo("Run this code!")
    my_todo_list = [my_todo_one]
    complete_todo(my_todo_list)
    view_todos(my_todo_list)