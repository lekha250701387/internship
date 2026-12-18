
from flask import Flask, render_template_string, request, redirect, session, url_for

app = Flask(__name__)
app.secret_key = "student_management_secret_key"

students = [
    {"id": 1, "name": "Arun", "department": "Computer Science", "email": "arun@gmail.com"},
    {"id": 2, "name": "Priya", "department": "Information Technology", "email": "priya@gmail.com"},
    {"id": 3, "name": "Rahul", "department": "Commerce", "email": "rahul@gmail.com"}
]


# ---------------- LOGIN PAGE ----------------

login_html = """
<!DOCTYPE html>
<html>
<head>
<title>Student Login</title>
<style>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
    font-family: Arial;
}
body {
    background: linear-gradient(135deg, #dbeafe, #ede9fe);
    min-height: 100vh;
    display: flex;
    justify-content: center;
    align-items: center;
}
.login-container {
    display: flex;
    width: 850px;
    min-height: 480px;
    background: white;
    border-radius: 18px;
    overflow: hidden;
    box-shadow: 0 8px 30px rgba(0,0,0,0.2);
}
.login-image {
    width: 50%;
    background:
        linear-gradient(#00000033, #00000033),
        url("https://images.unsplash.com/photo-1523240795612-9a054b0db644?w=1000");
    background-size: cover;
    background-position: center;
    display: flex;
    align-items: end;
    padding: 30px;
    color: white;
}
.login-image h2 {
    font-size: 30px;
}
.login-form {
    width: 50%;
    padding: 55px 40px;
}
.login-form h1 {
    color: #4338ca;
    margin-bottom: 10px;
}
.login-form p {
    color: #666;
    margin-bottom: 30px;
}
input {
    width: 100%;
    padding: 14px;
    margin-bottom: 20px;
    border: 1px solid #ccc;
    border-radius: 8px;
}
button {
    width: 100%;
    padding: 14px;
    border: none;
    border-radius: 8px;
    background: #4f46e5;
    color: white;
    font-size: 16px;
    cursor: pointer;
}
button:hover {
    background: #3730a3;
}
.error {
    color: red;
    margin-top: 15px;
}
@media(max-width:700px) {
    .login-container {
        width: 90%;
        flex-direction: column;
    }
    .login-image, .login-form {
        width: 100%;
    }
    .login-image {
        min-height: 200px;
    }
}
</style>
</head>
<body>

<div class="login-container">

    <div class="login-image">
        <h2>Welcome to<br>Student Portal</h2>
    </div>

    <div class="login-form">
        <h1>Student Login</h1>
        <p>Login to access your dashboard</p>

        <form method="POST" action="/">
            <input type="text" name="username"
                   placeholder="Enter Username" required>

            <input type="password" name="password"
                   placeholder="Enter Password" required>

            <button type="submit">Login</button>
        </form>

        <div class="error">{{ error }}</div>
    </div>

</div>

</body>
</html>
"""


# ---------------- HOME PAGE ----------------

home_html = """
<!DOCTYPE html>
<html>
<head>
<title>Home</title>
<style>
body {
    margin: 0;
    font-family: Arial;
    background: #f3f4f6;
}
header {
    background: #4338ca;
    color: white;
    padding: 20px 40px;
}
.container {
    padding: 40px;
    text-align: center;
}
.banner {
    background: linear-gradient(120deg, #4f46e5, #9333ea);
    color: white;
    padding: 70px 20px;
    border-radius: 15px;
}
.banner h1 {
    font-size: 38px;
}
button {
    padding: 13px 25px;
    border: none;
    background: white;
    color: #4338ca;
    border-radius: 7px;
    font-weight: bold;
    cursor: pointer;
}
.gallery {
    display: flex;
    justify-content: center;
    gap: 20px;
    margin-top: 30px;
    flex-wrap: wrap;
}
.gallery img {
    width: 250px;
    height: 160px;
    object-fit: cover;
    border-radius: 12px;
}
a {
    color: white;
    text-decoration: none;
}
</style>
</head>
<body>

<header>
    <h2>Student Management System</h2>
    <a href="/logout">Logout</a>
</header>

<div class="container">
    <div class="banner">
        <h1>Welcome to Our College</h1>
        <p>Manage student records easily and efficiently.</p>
        <br>
        <a href="/dashboard">
            <button>Go to Dashboard</button>
        </a>
    </div>

    <h2>Our Campus</h2>

    <div class="gallery">
        <img src="https://images.unsplash.com/photo-1562774053-701939374585?w=600">
        <img src="https://images.unsplash.com/photo-1523580494863-6f3031224c94?w=600">
        <img src="https://images.unsplash.com/photo-1503676260728-1c00da094a0b?w=600">
    </div>
</div>

</body>
</html>
"""


# ---------------- DASHBOARD ----------------

dashboard_html = """
<!DOCTYPE html>
<html>
<head>
<title>Student Dashboard</title>

<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>

<style>
* {
    box-sizing: border-box;
    font-family: Arial;
}
body {
    margin: 0;
    background: #f4f5fb;
}
header {
    background: #4338ca;
    color: white;
    padding: 20px 35px;
    display: flex;
    justify-content: space-between;
    align-items: center;
}
header a {
    color: white;
    text-decoration: none;
}
.container {
    padding: 30px;
}
.cards {
    display: flex;
    gap: 20px;
    flex-wrap: wrap;
}
.card {
    background: white;
    padding: 25px;
    flex: 1;
    min-width: 180px;
    border-radius: 12px;
    box-shadow: 0 3px 10px #ddd;
}
.card h2 {
    color: #4338ca;
}
.form-box {
    background: white;
    padding: 25px;
    margin-top: 25px;
    border-radius: 12px;
}
input {
    padding: 12px;
    margin: 5px;
    border: 1px solid #ccc;
    border-radius: 6px;
}
button {
    padding: 11px 18px;
    border: none;
    border-radius: 6px;
    background: #4f46e5;
    color: white;
    cursor: pointer;
}
table {
    width: 100%;
    background: white;
    border-collapse: collapse;
    margin-top: 20px;
}
th, td {
    padding: 14px;
    border-bottom: 1px solid #ddd;
    text-align: left;
}
th {
    background: #e0e7ff;
}
.delete {
    background: #dc2626;
}
.edit {
    background: #16a34a;
}
.search {
    margin-top: 25px;
}

/* GRAPH DESIGN */

.graph-container {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
    gap: 25px;
    margin-top: 30px;
}
.graph-box {
    background: white;
    padding: 25px;
    border-radius: 15px;
    box-shadow: 0 3px 12px #ddd;
    min-height: 350px;
}
.graph-box h2 {
    color: #4338ca;
    margin-bottom: 20px;
}
.graph-box canvas {
    max-height: 280px;
}

@media(max-width:600px) {
    .container {
        padding: 15px;
    }
    table {
        font-size: 12px;
    }
    th, td {
        padding: 7px;
    }
}
</style>
</head>

<body>

<header>
    <h2>Student Dashboard</h2>
    <div>
        <a href="/home">Home</a> |
        <a href="/logout">Logout</a>
    </div>
</header>

<div class="container">

    <h1>Dashboard Overview</h1>

    <div class="cards">
        <div class="card">
            <h3>Total Students</h3>
            <h2>{{ total }}</h2>
        </div>

        <div class="card">
            <h3>Departments</h3>
            <h2>{{ departments }}</h2>
        </div>

        <div class="card">
            <h3>College Portal</h3>
            <h2>Active</h2>
        </div>
    </div>

    <!-- DYNAMIC GRAPHS -->

    <div class="graph-container">

        <div class="graph-box">
            <h2>Department-wise Students</h2>
            <canvas id="barChart"></canvas>
        </div>

        <div class="graph-box">
            <h2>Student Percentage</h2>
            <canvas id="pieChart"></canvas>
        </div>

        <div class="graph-box">
            <h2>Student Statistics</h2>
            <canvas id="lineChart"></canvas>
        </div>

    </div>

    <div class="form-box">
        <h2>Add New Student</h2>

        <form method="POST" action="/add">
            <input type="text" name="name" placeholder="Student Name" required>
            <input type="text" name="department" placeholder="Department" required>
            <input type="email" name="email" placeholder="Email Address" required>
            <button type="submit">Add Student</button>
        </form>
    </div>

    <div class="search">
        <h2>Student Records</h2>

        <form method="GET" action="/dashboard">
            <input type="text" name="search" placeholder="Search student..."
                   value="{{ search }}">
            <button type="submit">Search</button>
            <a href="/dashboard">Show All</a>
        </form>
    </div>

    <table>
        <tr>
            <th>ID</th>
            <th>Name</th>
            <th>Department</th>
            <th>Email</th>
            <th>Actions</th>
        </tr>

        {% for student in students %}
        <tr>
            <td>{{ student.id }}</td>
            <td>{{ student.name }}</td>
            <td>{{ student.department }}</td>
            <td>{{ student.email }}</td>
            <td>
                <a href="/edit/{{ student.id }}">
                    <button class="edit">Edit</button>
                </a>

                <a href="/delete/{{ student.id }}"
                   onclick="return confirm('Delete this student?')">
                    <button class="delete">Delete</button>
                </a>
            </td>
        </tr>
        {% endfor %}
    </table>

</div>

<!-- GRAPH JAVASCRIPT -->

<script>

const departments = {{ dept_names | tojson }};
const counts = {{ dept_counts | tojson }};

const graphColors = [
    '#6366f1',
    '#a855f7',
    '#ec4899',
    '#14b8a6',
    '#f59e0b',
    '#06b6d4'
];

new Chart(document.getElementById('barChart'), {
    type: 'bar',
    data: {
        labels: departments,
        datasets: [{
            label: 'Number of Students',
            data: counts,
            backgroundColor: graphColors
        }]
    },
    options: {
        responsive: true,
        scales: {
            y: {
                beginAtZero: true,
                ticks: { precision: 0 }
            }
        }
    }
});

new Chart(document.getElementById('pieChart'), {
    type: 'pie',
    data: {
        labels: departments,
        datasets: [{
            data: counts,
            backgroundColor: graphColors
        }]
    },
    options: {
        responsive: true
    }
});

new Chart(document.getElementById('lineChart'), {
    type: 'line',
    data: {
        labels: departments,
        datasets: [{
            label: 'Number of Students',
            data: counts,
            borderColor: '#6366f1',
            backgroundColor: '#c4b5fd',
            fill: true,
            tension: 0.4
        }]
    },
    options: {
        responsive: true,
        scales: {
            y: {
                beginAtZero: true,
                ticks: { precision: 0 }
            }
        }
    }
});

</script>

</body>
</html>
"""


# ---------------- EDIT PAGE ----------------

edit_html = """
<!DOCTYPE html>
<html>
<head>
<title>Edit Student</title>
<style>
body {
    font-family: Arial;
    background: #eef2ff;
    padding: 50px;
}
.box {
    background: white;
    padding: 30px;
    max-width: 450px;
    margin: auto;
    border-radius: 12px;
}
input {
    width: 100%;
    padding: 12px;
    margin: 10px 0;
    box-sizing: border-box;
}
button {
    background: #4338ca;
    color: white;
    padding: 12px;
    border: none;
    cursor: pointer;
}
</style>
</head>
<body>

<div class="box">
    <h2>Edit Student Details</h2>

    <form method="POST">
        <input type="text" name="name" value="{{ student.name }}" required>
        <input type="text" name="department" value="{{ student.department }}" required>
        <input type="email" name="email" value="{{ student.email }}" required>
        <button type="submit">Update Student</button>
    </form>

    <br>
    <a href="/dashboard">Back to Dashboard</a>
</div>

</body>
</html>
"""


# ---------------- LOGIN CHECK ----------------

def login_required():
    return session.get("logged_in") is True


# ---------------- ROUTES ----------------

@app.route("/", methods=["GET", "POST"])
def login():
    error = ""

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()

        if username == "admin" and password == "12345":
            session["logged_in"] = True
            return redirect(url_for("home"))
        else:
            error = "Invalid Username or Password!"

    return render_template_string(login_html, error=error)


@app.route("/home")
def home():
    if not login_required():
        return redirect(url_for("login"))

    return render_template_string(home_html)


@app.route("/dashboard")
def dashboard():
    if not login_required():
        return redirect(url_for("login"))

    search = request.args.get("search", "").lower()

    filtered_students = [
        s for s in students
        if search in s["name"].lower()
        or search in s["department"].lower()
        or search in s["email"].lower()
    ]

    departments = len(set(s["department"] for s in students))

    # GRAPH DATA
    dept_names = sorted(set(s["department"] for s in students))

    dept_counts = [
        sum(1 for s in students if s["department"] == dept)
        for dept in dept_names
    ]

    return render_template_string(
        dashboard_html,
        students=filtered_students,
        total=len(students),
        departments=departments,
        search=search,
        dept_names=dept_names,
        dept_counts=dept_counts
    )


@app.route("/add", methods=["POST"])
def add():
    if not login_required():
        return redirect(url_for("login"))

    new_id = max([s["id"] for s in students], default=0) + 1

    students.append({
        "id": new_id,
        "name": request.form["name"],
        "department": request.form["department"],
        "email": request.form["email"]
    })

    return redirect(url_for("dashboard"))


@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    if not login_required():
        return redirect(url_for("login"))

    student = next((s for s in students if s["id"] == id), None)

    if student is None:
        return redirect(url_for("dashboard"))

    if request.method == "POST":
        student["name"] = request.form["name"]
        student["department"] = request.form["department"]
        student["email"] = request.form["email"]

        return redirect(url_for("dashboard"))

    return render_template_string(edit_html, student=student)


@app.route("/delete/<int:id>")
def delete(id):
    if not login_required():
        return redirect(url_for("login"))

    students[:] = [s for s in students if s["id"] != id]

    return redirect(url_for("dashboard"))


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


# ---------------- START SERVER ----------------

if __name__ == "__main__":
    print("Student Management System Started!")
    app.run(debug=True, port=5001)
