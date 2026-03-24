import os
while True:
    cc = input("Enter your OS.\nLinux / Win\n:").upper()
    if cc != "LINUX" and cc != "WIN":
        print("Check your input.")
    else:
        break
print("VDtime_v1.2_beta")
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
def show_task():
    for ind, item in enumerate(task, 1):
        print(f"{ind}: {item}")

while True:
    clear()
    choice =  input("Choose an action!\nA) View list\nB) Add item\nD) Complete task\nC) Delete item\n:").upper()
    if choice == "A":
        if task != []:
            clear()
            print("Task list:")
            show_task()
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
            print("Task list:")
            show_task()
            pause()
        else:
            clear()
            print("Cannot leave an empty string!")
            pause()
    elif choice == "D":
        if task != []:
            print("Completing task.")
            show_task()
            try:
                num = int(input("Task number:"))
                index = num - 1
                task[index] = task[index].replace(none, yes)
                print("Task list:")
                show_task()
                pause()
            except ValueError:
                clear()
                print("Error! You must enter a number.")
                pause()
            except IndexError:
                clear()
                print("Error! Task does not exist.")
                pause()

        else:
            clear()
            print("The list is empty")
            pause()
    elif choice == "C":
        if task != []:
            print("Deleting task.")
            show_task()
            try:
                num = int(input("Task number:"))
                index = num - 1
                task.pop(index)
                clear()
                print("Task list:")
                show_task()
                pause()
            except ValueError:
                clear()
                print("Error! You must enter a number.")
                pause()
            except IndexError:
                clear()
                print("Error! Task does not exist.")
                pause()
        else:
            clear()
            print("The list is already empty.")
            pause()
