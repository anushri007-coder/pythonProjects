#todo list

import tkinter as tk

tasks=[]

def showMenu():
    print("\n ----- TO DO LIST ---- ")
    print("\n 1. Add task \n 2. View tasks \n 3. Mark as done \n 4. Delete task \n 5. Exit")

def addTask():
    task=task_input.get()
    if task:
        tasks.append({"task":task, "Done":"Not complete"})
        refreshTasks()
        task_input.delete(0,tk.END)
        #print(task, "added to list!")

def refreshTasks():
    task_list.delete(0, tk.END)

    for i in tasks:
        if i["Done"] == "Complete":
            task_list.insert(tk.END, "✓ " + i["task"])
        else:
            task_list.insert(tk.END, i["task"])

def viewTask():
    if not tasks:
        print("No tasks yet!")
    print("TASK","   ","STATUS","\n")
    
    for i in tasks:
        print(i["task"],"    ",i["Done"],"\n")
        

def markDone():
    selected = task_list.curselection()

    if selected:
        index = selected[0]

        if index<len(tasks):
            tasks[index]["Done"] = "Complete"
            refreshTasks()

def deleteTask():
    selected = task_list.curselection()

    if selected:
        index = selected[0]

        if index<len(tasks):
            tasks.pop(index)
            refreshTasks()

'''while True:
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
        print("invalid input")'''

        
root = tk.Tk()
root.title("My To-Do List")
root.geometry("500x500")

heading = tk.Label(root, text="To-Do List",font=("Arial",24))
heading.pack(pady=20)

task_input=tk.Entry(root,width=35)
task_input.pack(pady=10)
task_input.get()

add_button=tk.Button(root,text="Add Task",command=addTask)
add_button.pack(pady=10)

task_list=tk.Listbox(root,width=45,height=12)
task_list.pack(pady=20)

done_button = tk.Button(root, text="Mark as Done", command=markDone)
done_button.pack(pady=10)

delete_button = tk.Button(root, text="Delete Task", command=deleteTask)
delete_button.pack(pady=10)

root.mainloop()
