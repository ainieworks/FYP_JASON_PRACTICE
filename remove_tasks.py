import json
def remove_task():

# Step 1: Load json data
    with open("data.json","r") as file:
        data = json.load(file)

# Step 2: Check if there is any completed task 
    if not data["completed_tasks"]:
        print("You don't have any task to remove from the list")
    else:
        print("\n Here are your completed tasks list: ")
        for i , task in enumerate(data["completed_tasks"],start=1):
            print(f"{i} . {task}")
# Step 3: Ask the user which task he wants to remove

    task_to_remove = input("\n Enter the task number you want to remove from the list: ")

    # Confirm if entered input is digit and lies in the completed tasks list
    if not task_to_remove.isdigit():
        print("Invalid input! Try again later.")
    else:
        index = int(task_to_remove) - 1    #Convert to zero base indexing
        if 0 <= index < len(data["completed_tasks"]):

        # Step 4: Delete that task from the list
            removed_task= data["completed_tasks"].pop(index)
    
          # Save the data back
            with open("data.json","w") as file:
                json.dump(data ,file, indent=4)

    # Inform the user that task deleted
            print(f"{removed_task} task removed successfully!")
        else:
             print(f"Enter a number between 1 and {len(data['completed_tasks'])}")
