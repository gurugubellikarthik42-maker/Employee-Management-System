employees = {}

def add_employee(emp_id, name, age, department):
    if emp_id in employees:
        print("Employee ID already exists.")
    else:
        employees[emp_id] = {"Name": name, "Age": age, "Department": department}
        print("Employee added successfully.")

def view_employees():
    if not employees:
        print("No employees found.")
    else:
        print(employees)

def update_employee(emp_id, name=None, age=None, department=None):
    if emp_id not in employees:
        print("Employee ID not found.")
    else:
        if name:
            employees[emp_id]["Name"] = name
        if age:
            employees[emp_id]["Age"] = age
        if department:
            employees[emp_id]["Department"] = department
        print("Employee details updated successfully.")

def delete_employee(emp_id):
    if emp_id in employees:
        del employees[emp_id]
        print("Employee deleted successfully.")
    else:
        print("Employee ID not found.")

# Example usage
if __name__ == "__main__":
    while True:
        print("\nEmployee Management System")
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Update Employee")
        print("4. Delete Employee")
        print("5. Exit")
        choice = input("Enter your choice: ")
        
        if choice == "1":
            emp_id = input("Enter Employee ID: ")
            name = input("Enter Name: ")
            age = input("Enter Age: ")
            department = input("Enter Department: ")
            add_employee(emp_id, name, age, department)
        elif choice == "2":
            view_employees()
        elif choice == "3":
            emp_id = input("Enter Employee ID to update: ")
            name = input("Enter New Name (or press Enter to skip): ") or None
            age = input("Enter New Age (or press Enter to skip): ") or None
            department = input("Enter New Department (or press Enter to skip): ") or None
            update_employee(emp_id, name, age, department)
        elif choice == "4":
            emp_id = input("Enter Employee ID to delete: ")
            delete_employee(emp_id)
        elif choice == "5":
            print("Exiting Employee Management System.")
            break
        else:
            print("Invalid choice. Please try again.")