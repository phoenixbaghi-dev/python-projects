import json
with open("task.json" , "r") as file:
    tasks = json.load(file)
while True:
    print("=====TASK MANAGER=====")
    print("add task")
    print("show tasks")
    print("delete task")
    print("complete task")
    print("Exit")
    choose = input("choose an option:") 

    if choose == "1":
        print("add task selected")
        tname = input("add your task").strip()
        task = {
            "title" : tname,
            "completed" : False
        }
        if not tname :
            print("You haven't entered anything.")
        else :
            tasks.append(task)
            with open("task.json", "w") as file:
                json.dump(tasks, file, indent=4)
    elif choose == "2":
        print("show task selected")
        if not tasks:
            print("No tasks available!")
        else:
            for number,task in enumerate(tasks, start=1):
                print(number,task["title"])
                if task["completed"] == True:
                    print("completed")
                else:
                    print("not completed")
    elif choose == "3":
        print("delete task selected")
        if not tasks:
            print("No tasks available!")
        else:
            for number , task in enumerate(tasks , start=1):
                print(number , task["title"])
            try:
                delete_number = int(input("choose an number:"))
                tasks.pop(delete_number - 1)
                
                with open("task.json", "w") as file:
                        json.dump(tasks, file, indent=4)
            except ValueError:
                print("please enter a number")
            except IndexError:
                print("Task number does not exist")
    elif choose == "4":
        print("complete task selected")
        if not tasks:
            print("No tasks available!")
        else:
            for number,task in enumerate(tasks, start=1):
                print(number,task["title"])
            try:
                complete_task = int(input("choose an number:"))
                if tasks[complete_task -1]["completed"] == True:
                        print("This task is already completed!")
                else:
                    tasks[complete_task -1]["completed"] = True
                    
                    with open("task.json", "w") as file:
                        json.dump(tasks, file, indent=4)
            except ValueError:
                print("please enter a number")
            except IndexError:
                print("Task number does not exist")            
    elif choose == "5":
        break
    else:
        print("Invalid option")
        