#Step 1
#Import all the functions or scripts 
import json
import add_tasks
import view_tasks
import remove_tasks
import clear_tasks
import view_goals


#Step 2: Diplay full menu
while True:

    menu=['Add task','View Task','Remove task','Clear all tasks','View your goals','Exit']
    print("\nHere is your main menu")
    for i, option in enumerate(menu,start=1):
        print(f"{i} . {option}")

    # Ask the user to navigate through main menu
    index = input("\nPlease enter the option number you want to navigate through: ")

    #Check if input is a digit and lies between the option numbers
    if not index.isdigit():
        print("Please enter the integer!")
    else:
        to_do=int(index) - 1    #Convert indexing to 0 base
    #Check if input is an option number...
        if  0 <= to_do < len(menu):
            if to_do == 0:
                add_tasks.add_task()
            elif to_do==1:
                view_tasks.view_task()
            elif to_do == 2:
                remove_tasks.remove_task()
            elif to_do ==3:
                clear_tasks.clear_all()
            elif to_do ==4:
                view_goals.view_goals()
            else:
                print("Exiting! Good bye.")
                break
            
        else:
            print(f"Please enter a number between 0 and {len(menu)}!")




