This is a python program that generates a todo list application for Lighting McQueen
The features: When you first open the app it welcomes him previewing the option to edit the list whether it is adding , removing , viewing or marking a task as done. It keeps displaying the menu after every step and you can quit once you finish the list 

## How it runs / Features :
1.I first created a function [show_menu] that prints the menu options using the print function
2.then I created a function to add a task [add_task] which asks the user for entering the task then adds it to the [tasks list] and consider it not done.
3[view_tasks] function; if there is no tasks it shows -no tasks yet!- and it ends the function. if there is i made a for loop using the enumerate function to loop through the tasks starting from 1 to the end of the tasks list and shows "✓" if the [done] is true other wise "✗"
4. [remove_tasks] ; if there is no tasks it ends the function. Then it starts an index (i) asking the user to type the tasks number while making sure it is an integer. If not it prints enter a valid number then it make sure that the number is a positive one and in the range of the saved tasks if not it prints invalid task number. . It deletes it from the list
5. [mark_done] ; the same as [remove_tasks] but instead of removing it turns done true.
6. Here I start the main function by greeting the user then ask him to choose an option from the main menu
7. By choosing an option it generates its function and it exits the app when choosing the quit option.

## Requirements:
no special libraries 
a python editor

## Challenges I faced:
I had a problem running the code because of the constant indentation in the code that I kept messing up.

That is it! Hope that helped!
