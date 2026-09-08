def main_menu():
    my_todos = []

    while True:
        print("--- To-do List Menu ---")
        print("1. View To-dos")
        print("2. Add To-do")
        print("3. Complete To-do")

        choice = input("Select an option: ")

        if choice == "1":
            view_todos(my_todos)
        elif choice == "2":
            add_todo(my_todos)
        elif choice == "3":
            complete_todo(my_todos)
        else:
            break