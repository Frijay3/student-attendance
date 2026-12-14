from flask import Flask, request

app = Flask(__name__)

students = {}

@app.route("/", methods=["GET"])
def home():
    return """
    <h1>Student Attendance System</h1>
    <form action="/register" method="post">
        <input name="name" placeholder="Student Name" required>
        <input name="reg" placeholder="Registration Number" required>
        <button>Register Student</button>
    </form>

    <h2>Mark Attendance</h2>
    <form action="/attendance" method="post">
        <input name="reg" placeholder="Registration Number" required>
        <select name="status">
            <option>Present</option>
            <option>Absent</option>
        </select>
        <button>Submit Attendance</button>
    </form>

    <h2>View Students</h2>
    <a href="/students">View Attendance Records</a>
    """

@app.route("/register", methods=["POST"])
def register():
    name = request.form["name"]
    reg = request.form["reg"]

    students[reg] = {
        "name": name,
        "attendance": []
    }

    return "Student registered successfully! <a href='/'>Back</a>"

@app.route("/attendance", methods=["POST"])
def attendance():
    reg = request.form["reg"]
    status = request.form["status"]

    if reg in students:
        students[reg]["attendance"].append(status)
        return "Attendance recorded! <a href='/'>Back</a>"

    return "Student not found! <a href='/'>Back</a>"

@app.route("/students")
def view_students():
    result = "<h1>Attendance Records</h1>"

    for reg, data in students.items():
        result += f"<p>{data['name']} ({reg}): {data['attendance']}</p>"

    return result

if __name__ == "__main__":
    app.run()
    