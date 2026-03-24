import os
while True:
    cc = input("Enter your OS.\nLinux / Win\n:").upper()
    if cc != "LINUX" and cc != "WIN":
        print("Check your input.")
    else:
        break
print("VDtime_v1.1_beta")
none = " - ❌"
yes = " - ✅"
task = []
def pause():
    input("Press Enter to continue!")
def clear():
    if cc == "LINUX":
        os.system('clear')
    elif cc == "WIN":
        os.system('cls')
while True:
    clear()
    choice =  input("Choose an action!\nA) View list\nB) Add item\nD) Complete task\nC) Delete item\n:").upper()
    if choice == "A":
        if task != []:
            clear()
            for item in task:
                print("Task list: " + item)
            pause()

        else:
            clear()
            print("The list is empty!")
            pause()
    elif choice == "B":
        mission = input("Write a task:")
        if mission != "":

            full_task = mission + none
            task.append(full_task)
            clear()
            for item in task:
                print("Task list: " + item)
            pause()
        else:
            clear()
            print("Cannot leave an empty string!")
            pause()
    elif choice == "D":
        if task != []:
            task[0] = task[0].replace(none, yes)
            clear()
            for item in task:
                print("Task list: " + item)
            pause()
        else:
            clear()
            print("The list is empty")
            pause()
    elif choice == "C":
        if task != []:
            task.pop()
            clear()
            for item in task:
                print("Task list: " + item)
            pause()
        else:
            clear()
            print("The list is already empty.")
            pause()
