from database import get_connection
from employee import employee

class EmployeeManager:

    def add_employee(self, name, age, salary):
        conn = get_connection()
        cursor = conn.cursor()

        query = 'INSERT INTO employees (name, age, salary) VALUES (%s, %s, %s)'
        cursor.execute(query, (name, age, salary))

        conn.commit()
        cursor.close()
        conn.close()

        print("Employee added successfully!")

    def list_employees(self):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute('SELECT name, age, salary FROM employees')
        rows = cursor.fetchall()

        if not rows:
            print('No employees found.')
        else:
            for row in rows:
                print(f"Name: {row[0]}, Age: {row[1]}, Salary: {row[2]}")

        cursor.close()
        conn.close()

    def delete_by_age(self, min_age, max_age):
        conn = get_connection()
        cursor = conn.cursor()

        query = "DELETE FROM employees WHERE age BETWEEN %s AND %s"
        cursor.execute(query, (min_age, max_age))

        conn.commit()
        cursor.close()
        conn.close()

        print("🗑 Employees deleted")

    def update_salary(self, name, new_salary):
        conn = get_connection()
        cursor = conn.cursor()

        query = "UPDATE employees SET salary=%s WHERE name=%s"
        cursor.execute(query, (new_salary, name))

        conn.commit()
        cursor.close()
        conn.close()

        print(" Salary updated")

    def find_employee(self, name):
        conn = get_connection()
        cursor = conn.cursor()

        query = "SELECT name, age, salary FROM employees WHERE name=%s"
        cursor.execute(query, (name,))
        row = cursor.fetchone()

        cursor.close()
        conn.close()

        if row:
            return employee(row[0], row[1], row[2])
        return None