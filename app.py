from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient

app = Flask(__name__)

# MongoDB connection
client = MongoClient("mongodb://localhost:27017/")
db = client["College"]
collection = db["students"]

@app.route('/')
def add_student():
    departments = [
        "Aeronautical Engineering",
        "Automobile Engineering",
        "Electronics Engineering",
        "Instrumentation Engineering",
        "Production Technology",
        "Rubber and Plastics Technology",
        "Information Technology",
        "Computer Technology",
        "Applied Sciences and Humanities"
    ]
    return render_template("add_student.html", departments=departments)

@app.route('/add', methods=['POST'])
def save_student():
    reg_no = request.form.get("register_number")
    first_name = request.form.get("first_name")
    last_name = request.form.get("last_name")
    department = request.form.get("department")
    semester = request.form.get("semester")
    subjects = request.form.getlist("subjects[]")

    data = {
        "Register Number": reg_no,
        "First Name": first_name,
        "Last Name": last_name,
        "Department": department,
        "Semester": semester,
        "Subjects": subjects
    }

    collection.insert_one(data)
    return redirect(url_for('view_students'))

@app.route('/view')
def view_students():
    students = list(collection.find({}, {'_id': 0}))
    return render_template("view_students.html", students=students)

if __name__ == "__main__":
    app.run(debug=True)