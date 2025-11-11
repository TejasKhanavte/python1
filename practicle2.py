def binary_search(numbers, key):
    numbers.sort()
    l, r = 0, len(numbers) - 1
    while l <= r:
        mid = (l + r) // 2
        if numbers[mid] == key:
            print(f"{key} found at index {mid}")
            return
        elif numbers[mid] < key:
            l = mid + 1
        else:
            r = mid - 1
    print("ELEMENT NOT FOUND")

def linear_search(numbers, key):
    for i, v in enumerate(numbers):
        if v == key:
            print(f"{key} found at index {i}")
            return
    print("ELEMENT NOT FOUND")

def main():
    while True:
        print("\n< MANUAL >")
        print("ENTER 1 FOR BINARY SEARCH")
        print("ENTER 2 FOR LINEAR SEARCH")
        print("ENTER 3 FOR EXIT")
        choice = input()
        if choice == '3':
            print("EXITING THE PROGRAM ><")
            break
        if choice not in ('1', '2'):
            print("Invalid choice — try again.")
            continue
 
        n = int(input("ENTER THE NO OF ELEMENTS U WANT TO ADD IN THE LIST: "))
        numbers = []
        for i in range(n):
            numbers.append(int(input("ENTER THE ELEMENT: ")))
        user_key = int(input("ENTER THE ELEMENT THAT U WANT TO FIND: "))

        if choice == '1':
            binary_search(numbers, user_key)
        else:
            linear_search(numbers, user_key)

if __name__ == "__main__":
    main()
