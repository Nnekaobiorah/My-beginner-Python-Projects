# function to display all tasks grouped by category
def display_task(tasks):
    # loop through each category in the dictionary
    for category in tasks:
        print("\n" + category)  # print category name with spacing

        # loop through all tasks inside that category
        for task in tasks[category]:
            print("_", task)  # print each task under the category


# function to add a new task
def add_task(tasks):
    # ask user for category name
    cat = input("Enter the task category: ")

    # if category does not exist, create it as an empty list
    if cat not in tasks:
        tasks[cat] = []

    # ask how many tasks user wants to add
    n = int(input("Enter the number of available tasks in this category: "))

    # loop n times to collect tasks
    for item in range(0, n):
        item = input("Enter a new task: ")  # get task from user
        tasks[cat].append(item)  # add task to the category list


# function to remove a task
def remove_task(tasks):
    # ask for category name
    cat = input("Enter the category: ")

    # check if category exists
    if cat in tasks:

        # ask for task to delete
        del_task = input("Enter the task you want to delete: ")

        # check if task exists in that category
        if del_task in tasks[cat]:
            tasks[cat].remove(del_task)  # remove the task
            print("Task removed")

            # if category becomes empty, delete the category itself
            if len(tasks[cat]) == 0:
                del tasks[cat]
        else:
            print("Task not found")  # task not in category
    else:
        print("Category not found")  # category does not exist


# function to mark a task as done
def done_tasks(tasks):
    # ask for category name
    done_cat = input("Enter the category: ")

    # check if category exists
    if done_cat in tasks:

        # ask for task name
        done_task = input("Enter the task you want to delete: ")

        # display completion message (note: task is not actually removed)
        print("\n" + done_cat)
        print(f"_ {done_task} done")


# dictionary to store all tasks grouped by category
all_tasks = {}

# main program loop (menu system)
while True:
    # display menu options
    print("To-do List Menu: \n 1. Add a task \n 2. View tasks \n 3. Mark task as done \n 4. Remove a task \n 5. Exit")

    # get user choice
    choice = input("Enter your choice: ")

    # add task option
    if choice == "1":
        add_task(all_tasks)

    # view tasks option
    elif choice == "2":
        display_task(all_tasks)

    # mark task as done option
    elif choice == "3":
        done_tasks(all_tasks)

    # remove task option
    elif choice == "4":
        remove_task(all_tasks)
        display_task(all_tasks)  # show updated list after removal

    # exit program option
    elif choice == "5":
        print("Thank you for using the To-do List")
        display_task(all_tasks)  # show final state before exiting
        break  # stop the loop and end program