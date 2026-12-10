#todo list

tasks=[]

def showMenu():
    print("\n ----- TO DO LIST ---- ")
    print("\n 1. Add task \n 2. View tasks \n 3. Mark as done \n 4. Delete task \n 5. Exit")

def addTask():
    task=input("Enter task:")
    tasks.append({"task":task, "Done":"Not complete"})
    print(task, "added to list!")

def viewTask():
    if not tasks:
        print("No tasks yet!")
    print("TASK","   ","STATUS","\n")
    
    for i in tasks:
        print(i["task"],"    ",i["Done"],"\n")
        

def markDone():
    if not tasks:
        print("No tasks yet!")
        
    ind=input("Enter completed task:")
    
    for i in tasks:
        if i["task"]==ind:
            i["Done"]="Complete"
            print("Task marked as completed ;)")
            return
    print("task not found")

def deleteTask():
    if not tasks:
        print("No tasks yet!")
        return
    
    ind=input("Enter task to be deleted:")
    
    for i in tasks:
        if i["task"]==ind:
            print(ind,"deleted!")
            tasks.remove(i)
            return
    print("Task not found")
    
    

   

while True:
    showMenu()
    ch=int(input("Enter choice:"))

    if ch==1:
        addTask()
    elif ch==2:
        viewTask()
    elif ch==3:
        markDone()
    elif ch==4:
        deleteTask()
    elif ch==5:
        print("Exiting...")
        break
    else:
        print("invalid input")
        
    
