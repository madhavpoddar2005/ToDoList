filename = "ToDoList.txt"


def readTasks():
    f = open(filename, "r")
    for n, line in enumerate(f, start=1):
        print(f"{n}:{line}", end="")
    f.close()

def addTask():
    f = open(filename, "a")
    task = input("Enter your task:")
    f.write(task + '\n')
    print("\n Task Added....\n")
    f.close()

def deleteTask():
    f = open(filename, "r")
    for n, line in enumerate(f, start=1):
        print(f"{n}:{line}", end="")
    f.close()
    f = open(filename, "r")
    lines=f.readlines()

    a = int(input("Enter the number of line you want to delete: "))
    f = open(filename,"w")
    for n,line in enumerate(lines, start=1):
        if n != a:
            f.write(line)
    print("\nTask deleted\n")
    f.close()
# def exit():
#     print("GOODBYE.....")
    
while True:
    print(
        """\n\n     TO DO LIST
        1. Read the list
        2. Add another task
        3. Delete a task
        4. Exit\n\n"""
    )

    opt = int(input("Enter your choice: "))

    if opt== 1:
        readTasks()
    elif opt ==2:
        addTask()
    elif opt == 3:
        deleteTask()
    elif opt ==4:
        print("\nGOODBYEEE....\n")
        break
    else:
        print("\n.....Invalid choice.....\n")
        
# while True:
#     options()
