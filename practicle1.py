def get_records():
    records = {}
    
    while True:
        name = input("Borrower name (blank to finish): ")
        if not name:
            break
        try:
            count_str = input(f"Number of books borrowed by {name}: ")
            count = int(count_str)
            if count < 0:
                print("enter a non-negative integer.")
                continue
        except ValueError:
            print("Try again.")
            continue
        records[name] = count
    return records

def compute_average(records):
    return sum(records.values()) / len(records) if records else 0

def find_max_min(records):
    values = list(records.values())
    non_zero = [v for v in values if v > 0]
    max_val = max(values) if values else None
    min_non_zero = min(non_zero) if non_zero else None
    return max_val, min_non_zero

def count_zero_borrowers(records):
    return list(records.values()).count(0)

def find_mode(records):
    from collections import Counter
    non_zero = [v for v in records.values() if v > 0]
    if not non_zero:
        return None
    counts = Counter(non_zero)
    mode_value, _ = counts.most_common(1)[0]
    return mode_value

def main():
    borrow_records = get_records()
    if not borrow_records:
        print("Exiting.")
        return

    options = {
        "1": lambda: print(f"Average books borrowed: {compute_average(borrow_records):.2f}"),
        "2": lambda: print(f"Max borrowed: {find_max_min(borrow_records)[0]}, Minimum (non-zero): {find_max_min(borrow_records)[1]}"),
        "3": lambda: print(f"People who borrowed 0 books: {count_zero_borrowers(borrow_records)}"),
        "4": lambda: print(f"Most common number of books borrowed (excluding zero): {find_mode(borrow_records)}"),
        "5": lambda: print("Exiting.") or exit()
    }

    while True:
        print("\nMenu:")
        print("1. Compute average")
        print("2. Find max and min (non-zero)")
        print("3. Count 0 book borrowers")
        print("4. Find most common borrow count")
        print("5. Exit")
        choice = input("Enter choice (1-5): ").strip()

        action = options.get(choice)
        if action:
            action()
            if choice == "5":
                break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
