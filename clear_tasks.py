import json
def clear_all():

    #Step 1: Load Json data
    with open("data.json","r") as f:
        data = json.load(f)

    # Step 2: Check if there is any completed task?
    if not data['completed_tasks']:
        print("There is no task to delete")
    else:
        user_will = str(input("\nAre you sure you want to clear all tasks? Yes or No : "))
        if user_will.lower()=='no':
            print("That's good")
        else:
            with open("data.json","w") as f:
                data['completed_tasks'].clear()
            
            with open("data.json","w") as f:
                json.dump(data,f,indent=4)
            print("Cleared all tasks done!")
    
    