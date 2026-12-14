
from flask import Flask, request, redirect, url_for
from datetime import datetime

app = Flask(__name__)

students = {}


@app.route("/")
def home():
    total_students = len(students)

    present = sum(
        1 for student in students.values()
        if student["attendance"] and student["attendance"][-1]["status"] == "Present"
    )

    absent = sum(
        1 for student in students.values()
        if student["attendance"] and student["attendance"][-1]["status"] == "Absent"
    )

    attendance_rate = round((present / total_students) * 100) if total_students else 0

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>EduTrack | Attendance System</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">

        <style>
            * {{
                margin: 0;
                padding: 0;
                box-sizing: border-box;
                font-family: 'Segoe UI', sans-serif;
            }}

            body {{
                background: #f3f5fb;
                color: #26324b;
            }}

            .sidebar {{
                width: 245px;
                height: 100vh;
                background: #17213b;
                position: fixed;
                padding: 30px 20px;
                color: white;
            }}

            .logo {{
                font-size: 25px;
                font-weight: bold;
                margin-bottom: 45px;
                color: #8c9eff;
            }}

            .sidebar a {{
                display: block;
                color: #c5cce0;
                text-decoration: none;
                padding: 15px;
                margin: 10px 0;
                border-radius: 10px;
                transition: 0.3s;
            }}

            .sidebar a:hover {{
                background: #34446c;
                color: white;
            }}

            .main {{
                margin-left: 245px;
                padding: 35px;
            }}

            .topbar {{
                display: flex;
                justify-content: space-between;
                align-items: center;
                margin-bottom: 35px;
                flex-wrap: wrap;
                gap: 15px;
            }}

            .topbar h1 {{
                font-size: 27px;
                color: #17213b;
            }}

            .topbar p {{
                color: #858da3;
                margin-top: 6px;
            }}

            .profile {{
                background: white;
                padding: 12px 20px;
                border-radius: 12px;
                color: #58617a;
                box-shadow: 0 3px 15px #00000008;
            }}

            .stats {{
                display: grid;
                grid-template-columns: repeat(4, 1fr);
                gap: 20px;
                margin-bottom: 30px;
            }}

            .card {{
                background: white;
                padding: 25px;
                border-radius: 15px;
                box-shadow: 0 5px 20px #26324b0b;
                border: 1px solid #edf0f7;
            }}

            .card h3 {{
                color: #858da3;
                font-size: 14px;
                font-weight: 500;
                margin-bottom: 15px;
            }}

            .card h2 {{
                font-size: 30px;
                color: #17213b;
            }}

            .blue {{ border-left: 5px solid #6478f5; }}
            .green {{ border-left: 5px solid #20b486; }}
            .red {{ border-left: 5px solid #ef6575; }}
            .purple {{ border-left: 5px solid #a17bf5; }}

            .content {{
                display: grid;
                grid-template-columns: 1fr 1fr;
                gap: 25px;
            }}

            .section-title {{
                font-size: 19px;
                margin-bottom: 22px;
                color: #17213b;
            }}

            input, select {{
                width: 100%;
                padding: 13px;
                margin-bottom: 17px;
                border: 1px solid #e0e4ef;
                border-radius: 9px;
                outline: none;
                background: #fafbfe;
                font-size: 14px;
            }}

            input:focus, select:focus {{
                border-color: #6478f5;
                background: white;
            }}

            button {{
                width: 100%;
                padding: 14px;
                border: none;
                border-radius: 9px;
                color: white;
                font-size: 15px;
                font-weight: bold;
                cursor: pointer;
                background: linear-gradient(135deg, #6478f5, #8056db);
                transition: 0.3s;
            }}

            button:hover {{
                transform: translateY(-2px);
                box-shadow: 0 5px 15px #6478f555;
            }}

            .records {{
                margin-top: 25px;
            }}

            .records a {{
                color: #6478f5;
                text-decoration: none;
                font-weight: bold;
            }}

            .footer {{
                text-align: center;
                margin-top: 40px;
                color: #9299aa;
                font-size: 13px;
            }}

            @media(max-width: 1000px) {{
                .stats {{
                    grid-template-columns: repeat(2, 1fr);
                }}
            }}

            @media(max-width: 700px) {{
                .sidebar {{
                    position: relative;
                    width: 100%;
                    height: auto;
                }}

                .sidebar a {{
                    display: inline-block;
                    padding: 10px;
                }}

                .main {{
                    margin-left: 0;
                    padding: 20px;
                }}

                .content {{
                    grid-template-columns: 1fr;
                }}

                .stats {{
                    grid-template-columns: 1fr 1fr;
                }}
            }}

            @media(max-width: 400px) {{
                .stats {{
                    grid-template-columns: 1fr;
                }}
            }}
        </style>
    </head>

    <body>

        <div class="sidebar">
            <div class="logo">✦ EduTrack</div>

            <a href="/">▣ Dashboard</a>
            <a href="#register">＋ Register Student</a>
            <a href="#attendance">◷ Mark Attendance</a>
            <a href="/students">▤ Student Records</a>
        </div>

        <div class="main">

            <div class="topbar">
                <div>
                    <h1>Dashboard Overview</h1>
                    <p>Welcome to your student attendance management system.</p>
                </div>

                <div class="profile">Administrator &nbsp; ●</div>
            </div>

            <div class="stats">

                <div class="card blue">
                    <h3>Total Students</h3>
                    <h2>{total_students}</h2>
                </div>

                <div class="card green">
                    <h3>Present Today</h3>
                    <h2>{present}</h2>
                </div>

                <div class="card red">
                    <h3>Absent Today</h3>
                    <h2>{absent}</h2>
                </div>

                <div class="card purple">
                    <h3>Attendance Rate</h3>
                    <h2>{attendance_rate}%</h2>
                </div>

            </div>

            <div class="content">

                <div class="card" id="register">
                    <h2 class="section-title">＋ Register New Student</h2>

                    <form action="/register" method="post">
                        <input name="name"
                               placeholder="Enter student's full name"
                               required>

                        <input name="reg"
                               placeholder="Enter registration number"
                               required>

                        <button type="submit">Register Student</button>
                    </form>
                </div>

                <div class="card" id="attendance">
                    <h2 class="section-title">◷ Mark Attendance</h2>

                    <form action="/attendance" method="post">
                        <input name="reg"
                               placeholder="Student registration number"
                               required>

                        <select name="status">
                            <option value="Present">Present</option>
                            <option value="Absent">Absent</option>
                        </select>

                        <button type="submit">Submit Attendance</button>
                    </form>
                </div>

            </div>

            <div class="card records">
                <h2 class="section-title">Student Management</h2>
                <p style="color:#858da3; margin-bottom:15px;">
                    Manage student profiles and view attendance history.
                </p>

                <a href="/students">View All Student Records →</a>
            </div>

            <div class="footer">
                © 2026 EduTrack Student Management System.
                All Rights Reserved.
            </div>

        </div>

    </body>
    </html>
    """


@app.route("/register", methods=["POST"])
def register():
    name = request.form["name"].strip()
    reg = request.form["reg"].strip()

    if reg in students:
        return "Student already registered! <a href='/'>Go Back</a>"

    students[reg] = {
        "name": name,
        "attendance": []
    }

    return redirect(url_for("home"))


@app.route("/attendance", methods=["POST"])
def attendance():
    reg = request.form["reg"].strip()
    status = request.form["status"]

    if reg in students and status in ["Present", "Absent"]:
        students[reg]["attendance"].append({
            "status": status,
            "date": datetime.now().strftime("%d-%m-%Y %H:%M")
        })

        return redirect(url_for("students_page"))

    return "Student not found! <a href='/'>Go Back</a>"


@app.route("/students")
def students_page():

    result = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Student Records | EduTrack</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <style>
            body {
                background: #f3f5fb;
                font-family: 'Segoe UI', sans-serif;
                padding: 35px;
                color: #26324b;
            }

            .container {
                max-width: 1000px;
                margin: auto;
                background: white;
                padding: 30px;
                border-radius: 15px;
                box-shadow: 0 5px 25px #0000000b;
                overflow-x: auto;
            }

            h1 {
                color: #17213b;
                margin-bottom: 25px;
            }

            table {
                width: 100%;
                border-collapse: collapse;
                min-width: 600px;
            }

            th, td {
                text-align: left;
                padding: 16px;
                border-bottom: 1px solid #edf0f7;
            }

            th {
                background: #f5f6fc;
                color: #69738c;
            }

            .present {
                color: #159b71;
                font-weight: bold;
            }

            .absent {
                color: #e45569;
                font-weight: bold;
            }

            a {
                display: inline-block;
                margin-top: 25px;
                text-decoration: none;
                color: white;
                background: #6478f5;
                padding: 12px 20px;
                border-radius: 8px;
            }
        </style>
    </head>

    <body>
        <div class="container">
            <h1>Student Attendance Records</h1>

            <table>
                <tr>
                    <th>Student Name</th>
                    <th>Registration Number</th>
                    <th>Attendance History</th>
                </tr>
    """

    for reg, data in students.items():
        history = ""

        for record in data["attendance"]:
            status = record["status"]
            css_class = "present" if status == "Present" else "absent"

            history += (
                f"<p class='{css_class}'>"
                f"{status} - {record['date']}</p>"
            )

        if not history:
            history = "No attendance recorded"

        result += f"""
            <tr>
                <td>{data['name']}</td>
                <td>{reg}</td>
                <td>{history}</td>
            </tr>
        """

    result += """
            </table>

            <a href="/">← Back to Dashboard</a>
        </div>
    </body>
    </html>
    """

    return result


if __name__ == "__main__":
    app.run(debug=True)
