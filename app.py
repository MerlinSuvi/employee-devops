from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

# MySQL Database Connection
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Suvi@12345",
        database="employee_db"
    )


# Home Page - Display Employees
@app.route("/")
def home():
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM employees")
    employees = cursor.fetchall()

    cursor.close()
    db.close()

    return render_template("index.html", employees=employees)
@app.route('/add', methods=['POST'])
def add_employee():
    name = request.form['name']
    email = request.form['email']
    department = request.form['department']
    salary = request.form['salary']

    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute(
        "INSERT INTO employees (name, email, department, salary) VALUES (%s, %s, %s, %s)",
        (name, email, department, salary)
    )

    db.commit()
    cursor.close()
    db.close()

    return redirect(url_for('home'))
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_employee(id):

    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    if request.method == 'POST':

        name = request.form['name']
        email = request.form['email']
        department = request.form['department']
        salary = request.form['salary']

        cursor.execute("""
            UPDATE employees
            SET name=%s, email=%s, department=%s, salary=%s
            WHERE id=%s
        """, (name, email, department, salary, id))

        db.commit()
        cursor.close()
        db.close()

        return redirect(url_for('home'))

    cursor.execute(
        "SELECT * FROM employees WHERE id=%s", (id,)
    )

    employee = cursor.fetchone()

    cursor.close()
    db.close()

    return render_template('edit.html', employee=employee)
@app.route('/delete/<int:id>', methods=['POST'])
def delete_employee(id):

    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute(
        "DELETE FROM employees WHERE id=%s",
        (id,)
    )

    db.commit()

    cursor.close()
    db.close()

    return redirect(url_for('home'))

if __name__ == "__main__":
    app.run(debug=True)