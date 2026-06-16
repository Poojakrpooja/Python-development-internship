class Library:
    def _init_(self):
        self.records = {}

    def add_record(self, name, days_late):
        self.records[name] = days_late

    def calculate_penalty(self, days_late):
        if days_late > 15:
            return 150
        elif days_late > 10:
            return 100
        elif days_late > 5:
            return 50
        else:
            return 0

    def show_penalties(self):
        for name, days in self.records.items():
            penalty = self.calculate_penalty(days)
            print(f"{name}: Late by {days} days → Penalty = ₹{penalty}")


# --- Main program ---
lib = Library()

n = int(input("Enter number of students/books: "))

for _ in range(n):
    name = input("Enter student name: ")
    days = int(input("Enter number of late days: "))
    lib.add_record(name, days)

print("\n--- Penalty Records ---")
lib.show_penalties()