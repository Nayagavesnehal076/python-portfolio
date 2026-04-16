from utils import EmployeeManager

def menu():
    manager = EmployeeManager()

    while True:
        print("\n===== Employee System =====")
        print("1. Add Employee")
        print("2. List Employees")
        print("3. Delete by Age")
        print("4. Update Salary")
        print("5. Find Employee")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Name: ")
            age = int(input("Age: "))
            salary = float(input("Salary: "))
            manager.add_employee(name, age, salary)

        elif choice == "2":
            manager.list_employees()

        elif choice == "3":
            min_age = int(input("Min Age: "))
            max_age = int(input("Max Age: "))
            manager.delete_by_age(min_age, max_age)

        elif choice == "4":
            name = input("Name: ")
            salary = float(input("New Salary: "))
            manager.update_salary(name, salary)

        elif choice == "5":
            name = input("Enter name: ")
            emp = manager.find_employee(name)
            if emp:
                print(emp)
            else:
                print("Employee not found")

        elif choice == "6":
            print("Exiting...")
            break

        else:
            print("Invalid choice")

if __name__ == "__main__":
    menu()