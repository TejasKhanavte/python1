queue = []

while True:
    print("\n1.Add  2.Process  3.Show  4.Cancel  5.Exit")
    choice = input("Choice: ")

    if choice == '1':
        try: 
            n = int(input("How many? "))
            for _ in range(n):
                queue.append(input("Event: "))
        except ValueError:
            print("Invalid number.")
    elif choice == '2':
        if queue:
            print("Processed:", queue.pop(0))
        else:
            print("No events.")
    elif choice == '3':
        if queue:
            print("Pending:", queue)
        else:
            print("No events.")
    elif choice == '4':
        e = input("Cancel which event? ")
        if e in queue:
            queue.remove(e)
            print("Cancelled:", e)
        else:
            print("Not found.")
    elif choice == '5':
        break
    else:
        print("Invalid choice.")
