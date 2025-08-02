import json
def view_goals():
    with open("data.json","r") as f:
        data = json.load(f)
    
    if not data["goals"]:
        print("You don't have any goals set for now!")
    else:
        print("-------Your Goals-------")
        for i , goal in enumerate(data["goals"],start=1):
            print(f"{i} . {goal}")