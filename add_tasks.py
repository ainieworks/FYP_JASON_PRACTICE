import json
from datetime import datetime

# Step 1.Load the data
def add_task():
    with open ("data.json","r") as file:
        data = json.load(file)

# Step 2: Ask the user to type in a new completed task
    new_task = input("Enter the new task you completed just now: ")
    today = datetime.now().strftime("%Y-%m-%d")


  # Step 3: Create a dictionary to store new task and date
    completed_task ={"task" : new_task , "date": today}

# Step 3: Add that tasks to completed tasks list

    data['completed_tasks'].append(completed_task)

#Step 4: Add the saved data back to the file
    with open("data.json","w") as file:
        json.dump(data,file , indent = 4)

# Confirm to the user that it's added
    print("\n New task added to the list successfully!")

