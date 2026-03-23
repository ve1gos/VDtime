import os
print("VDtime_v1_beta")
none = " - ❌"
yes = " - ✅"
task = []
def pause():
    input("Нажми Enter, чтобы продолжить!")
while True:
    os.system('clear')
    choice =  input("Выбери дейсивие!\nA) Посмотреть список\nB) Добавить элемент\nD) Выполнить задачу\nC) Удалить элемент\n:").upper()
    if choice == "A":
        if task != []:
            os.system('clear')
            for item in task:
                print("Список задач: " + item)
            pause()

        else:
            os.system('clear')
            print("Список пустой!")
            pause()
    elif choice == "B":
        mission = input("Запиши задачу:")
        if mission != "":

            full_task = mission + none
            task.append(full_task)
            os.system('clear')
            for item in task:
                print("Список задач: " + item)
            pause()
        else:
            os.system('clear')
            print("Нельзя оставлять пустую строку!")
            pause()
    elif choice == "D":
        if task != []:
            task[0] = task[0].replace(none, yes)
            os.system('clear')
            for item in task:
                print("Список задач: " + item)
            pause()
        else:
            os.system('clear')
            print("список пуст")
            pause()
    elif choice == "C":
        if task != []:
            task.pop()
            os.system('clear')
            for item in task:
                print("Список задач: " + item)
            pause()
        else:
            os.system('clear')
            print("Список уже пустой.")
            pause()