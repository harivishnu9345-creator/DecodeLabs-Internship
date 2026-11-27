def main():
    my_task = []
    option = 0
    while option <= 3:
        
        print("(1) Add  task (2) display tasks (3) exit ")
        try:
            option = int(input("enter one of the options:"))
        except ValueError:
            print("enter integers in the menu")
        if option == 1:
            task = input("Enter task to add:")
            my_task.append(task)
        elif option == 2:
            for index,task in enumerate(my_task):
                index +=1
                print(index,")",task )
        elif option == 3:
            print("Terminated")
            break
        else:
            print("valid options")
        
        



if __name__ == "__main__":
    main()