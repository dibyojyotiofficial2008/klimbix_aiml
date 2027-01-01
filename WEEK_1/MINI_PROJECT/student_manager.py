class MarksManager:
    def __init__(self):
        self.records = {}

    def add_student(self, name, marks):
        self.records[name] = marks

    def average(self, name):
        marks = self.records[name]
        return sum(marks) / len(marks)

    def topper(self):
        best_name = ""
        best_avg = -1

        for name in self.records:
            avg = self.average(name)
            if avg > best_avg:
                best_avg = avg
                best_name = name

        return best_name

    def save(self, filename="marks.txt"):
        file = open(filename, "w")
        for name in self.records:
            avg = self.average(name)
            file.write(f"{name}: {avg}\n")
        file.close()


manager = MarksManager()

while True:
    print ("==========MENU==========")
    print("\n1. Add student \n2. Show average \n3. Show topper \n4. Save \n5. Exit")
    choice = input("Choose: ")

    try:
        if choice == "1":
            name = input("Name: ").strip()
            if name == "":
                print("Name cannot be empty.")
                continue

            m1 = int(input("Mark 1: "))
            m2 = int(input("Mark 2: "))
            m3 = int(input("Mark 3: "))
            manager.add_student(name, [m1, m2, m3])
            print("Student added!")

        elif choice == "2":
            name = input("Name: ").strip()
            if name not in manager.records:
                print("Student not found.")
                continue

            avg = manager.average(name)
            print("Average:", avg)

            if avg >= 80:
                print("Grade: A")
            elif avg >= 60:
                print("Grade: B")
            elif avg >= 40:
                print("Grade: C")
            else:
                print("Grade: F")

        elif choice == "3":
            if len(manager.records) == 0:
                print("No students added yet.")
            else:
                print("Topper:", manager.topper())

        elif choice == "4":
            manager.save()
            print("Saved to marks.txt")

        elif choice == "5":
            print("Bye!")
            break

        else:
            print("Please enter 1 to 5")

    except ValueError:
        print("Wrong input! Please enter numbers for marks.")