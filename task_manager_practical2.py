# ===== Importing external modules ===========
import datetime

#  ==== Login Section ====
def login(login_database):
    print("Please login. (user or admin)")
    print(f"This is a list of everyone inside the databases: {login_database}!")
    while True:
        username = input("Enter username: ")
        password = input("Enter password: ")


        if username in login_database:
            print("username successful!")
            if login_database[username] == password:
                print("password successful!")
                break
            else:
                print("password incorrect")      
        else:
            print("Invalid username or password. Try again")



    return username
# Function to read users from file
def read_users(filename):
    users = {}
    try:
        with open('user.txt', 'r') as file:
            for line in file:
                parts = line.strip().split(',')
                if len(parts) == 2: 
                    username, password = parts
                    users[username] = password
    except Exception as e:
        print(f"Error reading user file: {e}")
    return users

# Register a new user
def register_user():
    # Open the user.txt file in read mode to check for existing names
    with open('user.txt', 'r') as file:
        existing_users = file.readlines()
    all_users = {}
    for users in existing_users:
        users_split = users.strip().split(',')
        all_users [users_split[0]] = users_split[1]
    print(all_users)
    while True:
        username = input("Enter a new username: ")
        password = input("Enter a new password: ")
        password_confirmation = input("Confirm your password: ")

    # Checking if the usrname already exists:
        if username in all_users:
            print("Error: Username already exists. Try a different username.")
            continue
        if password != password_confirmation:
            print("Password incorrect")
            continue
            # If username is unique, add it  to the file
        with open('user.txt', 'a') as file:
            file.write(f"{username},{password} \n")# Append the new username 
        print("User registered successfully!")
        break    # Exiting loop
 

# Adding a new task 
def add_task():
    username = input("Enter the username of the person assigned to the task: ")
    title = input("Enter the title of the task: ")
    description = input("Enter the description of the task: ")
    due_date = input("Enter the due date (YYYY-MM-DD): ")
    created_at = datetime.date.today()
    completed = "No"

    task = [username, title, description, str(created_at), due_date, completed]
    with open('tasks.txt', 'a') as file:
        file.write( '\n'+", ".join(task))
        print("Task added successfully!")

def view_all_tasks():
    try:
        with open('tasks.txt', 'r') as file:
            tasks = file.readlines()
            
            for task in tasks:
                # Adjusting the split character based on file format
                username, title, description, \
                due_date, created_at, completed = task.strip().split(',')
                print(f"Task: {title}\nAssigned to: {username}")   
                print(f"\nDescription: {description}, \nDue date: {due_date},")
                print(f"\nCreated at: {created_at}, \nCompleted: {completed}")
    except FileNotFoundError:
        print("No tasks found.")
    

def view_my_tasks(current_user):
        # Opening the task file
        with open('tasks.txt', 'r') as file:
            tasks = file.readlines()

        user_tasks = []

        for task in tasks:
            # Adjusting the split character based on the file format 
            task_details = task.strip().split(',')
            if len(task_details) == 5:
                user, title, description, assigned_to, completed = task_details
                if assigned_to == current_user:
                    user_tasks.append((title, description, completed))
            else:
                print(f"Warning: Task format invalid for task: {task} \n")

        if not user_tasks:
            print("No tasks found.")
            return user_tasks

        # Display tasks with corresponding numbers
        print("Your Tasks:")
        for idx, (title, description, completed) in enumerate(user_tasks):
            status = "Completed" if completed.lower() == "yes" else "Pending"
            print(f"{idx + 1}. Title: {title} \n Description: {description} \n Status {status} \n")

        # User selects a task
        task_selection = input("Select a task number to edit or mark as complete," \
                        "or input '-1' to return: ")
        
        if task_selection == "1":
            return
        
        try:
            task_index = int(task_selection) - 1
            if 0 <= task_index < len(user_tasks): 
                selected_task = user_tasks[task_index]
                task_title, task_description, task_completed = selected_task

                action = input(f"Would you like to mark the test '{task_title}' as completed (Yes/No)")
                if  action.lower() == "yes":
                    # Marking the test as complete
                    user_tasks[task_index] = (task_title, task_description, "yes")
                    print(f"Task '{task_title}' marked as cpompleted!")
                elif action.lower() == "no":
                    edit_option = input("Would you like to edit the task? (Yes/No): ")
                    if edit_option.lower() == "yes":
                        new_assigned_to = input("Enter the new assinged user "\
                                                "(leave blank to keep current): ")
                        new_due_date = input("Enter the new due date "\
                                             "(leave blank to keep current): ")
                        # Update logic would go here
                        print("Task edited successfully!")
            else:
                print("Invalid selection. Please enter a number.")
        except ValueError:
            print("Invalid selection. Please enter a number.")

        except FileNotFoundError:
            print("No tasks found.")

def generate_reports():

    total_tasks = int(input("Enter the total number of tasks generated and tracked: "))
    completed_tasks = int(input("Enter the total number of completed tasks: "))
    incompleted_tasks = int(input("Enter the total numer of incompleted tasks: "))
    overdue_tasks = int(input("Enter the total number of: "))

    # Saving to task_overview.txt
    with open('task_overview.txt', 'w') as task_file:
        task_file.write(f"Total number of tasks: {total_tasks}\n")
        task_file.write(f"Total number of completed tasks: {completed_tasks}\n")    
        task_file.write(f"Total number of incompleted tasks: {incompleted_tasks}\n")    
        task_file.write(f"Total numer of overdue tasks: {overdue_tasks}\n")    
        task_file.write(f"Percentage of tasks that are incomplete: \
                        {round((incompleted_tasks / total_tasks) * 100, 2) \
                        if total_tasks > 0 else 0}%\n")      
        task_file.write(f"Percentage of tasks are overdue: \
                        {round((overdue_tasks / total_tasks) * 100, 2) \
                        if total_tasks > 0 else 0}%\n")
        

def load_tasks(filename):
    tasks = []
    try:
        with open(filename, 'r') as file:
            for line in file:
                tasks.append(line.strip().split(", "))
    except FileNotFoundError:
        print("File not found.")
    return tasks


# Display menu for non admin menu
def display_non_admin_menu():
    print("\nUser Menu")
    print("a - add task")
    print("va - view all tasks")
    print("vm - view my tasks")
    print("e - exit")

# Display menu for admin menu
def display_admin_menu():
    print("\naAdmin Menu")
    print("r - register user")    
    print("a - add task")
    print("va - view all tasks")
    print("vm - view my task")
    print("vc - view completed task")
    print("del - delete tasks")
    print("ds - display statistics")
    print("gr - generate reports")
    print("e - exit")   

def menu_options(current_user):

    choice = input("Select an option: ")
    if choice == 'r':
        register_user()
    elif choice == 'a':
        add_task()
        if choice == 'admin':
            print(display_admin_menu())
    elif choice == 'va':
        view_all_tasks()
    elif choice == 'vm':
        view_my_tasks(current_user)
    elif choice == 'e':
        exit()

# Main menu interaction
def main():
   while True:
    login_database = read_users('user.txt') #username assigned once 
   
    print(login_database)
    tasks = load_tasks('tasks.txt')
    
    logged_in_user = login(login_database) #username assigned twice
    print(f"This user is logged in: {logged_in_user}")
    print(f"Logged in username: {logged_in_user}")
    
    if logged_in_user == 'admin':
        print("Admin is logged in")
        while True:
            display_admin_menu()
            menu_options(logged_in_user)
            choice = input("Select an option: ")
            if choice == 'e':
                print("Exiting...")
                break
            # Handle admin actions here
    else: 
        while True:
            display_non_admin_menu()
            menu_options(logged_in_user)
            choice = input("Select an option: ")
            if choice == 'e':
                print("Exiting...")
                break
            # Handle user actions here

if __name__ == "__main__":
    main()