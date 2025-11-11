class Editor:
    def __init__(self):
        self.text = ""
        self.undo_stack = []
        self.redo_stack = []

    def write(self, new_text):
        self.undo_stack.append(self.text)
        self.text += new_text
        self.redo_stack.clear()

    def undo(self):
        if self.undo_stack:
            self.redo_stack.append(self.text)
            self.text = self.undo_stack.pop()
        else:
            print("Nothing to undo!")

    def redo(self):
        if self.redo_stack:
            self.undo_stack.append(self.text)
            self.text = self.redo_stack.pop()
        else:
            print("Nothing to redo!")

    def show(self):
        print("Text:", self.text)


editor = Editor()

while True:
    print("\n1. Write  2. Undo  3. Redo  4. Show  5. Exit")
    choice = input("Choose: ")

    if choice == "1":
        editor.write(input("Enter text: "))
    elif choice == "2":
        editor.undo()
    elif choice == "3":
        editor.redo()
    elif choice == "4":
        editor.show()
    elif choice == "5":
        break
    else:
        print("Invalid choice.")
