import json
from datetime import datetime
def view_task():
# Step 1 : Open the data.json file read
    with open ("data.json", "r") as file:
        data = json.load(file)

# Step 2: Access the list called completed_tasks from that dictionary
    if  not data["completed_tasks"]:
         print("You have no data to show!")
    else:
        print("\n Your completed tasks: " )
        for i , task in enumerate(data["completed_tasks"],start=1):
            task_title= task['task']    #Extracting task name for beautiful display
            date_str = task['date']      #Extracting task date in string form so we can covert it in object
            date_obj=datetime.strptime(date_str,"%Y-%m-%d")     #Converting date string to real time
            formatted_date = date_obj.strftime("%A,%d %b %y")    #Formating beautifully
        

            print(f"{i} .  {task_title} Added on {formatted_date} .")