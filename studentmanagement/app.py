
from flask import Flask, request, render_template_string, redirect, url_for

app = Flask(__name__)

students = []
next_id = 1

html = """
<!DOCTYPE html>
<html>
<head>
    <title>Student Management System</title>

    <style>
        * {
            box-sizing: border-box;
        }

        body {
            margin: 0;
            font-family: Arial, sans-serif;
            background: #f1f5f9;
        }

        header {
            background: linear-gradient(120deg, #172554, #2563eb);
            color: white;
            padding: 25px;
            text-align: center;
        }

        header h1 {
            margin: 0;
        }

        .banner {
            height: 280px;
            background:
                linear-gradient(#17255488, #17255488),
                url("https://images.unsplash.com/photo-1523050854058-8df90110c9f1?w=1400");
            background-size: cover;
            background-position: center;
            display: flex;
            justify-content: center;
            align-items: center;
            color: white;
            text-align: center;
        }

        .banner h2 {
            font-size: 38px;
        }

        .container {
            width: 90%;
            max-width: 1000px;
            margin: 30px auto;
        }

        .cards {
            display: flex;
            gap: 20px;
            margin-bottom: 25px;
        }

        .card {
            flex: 1;
            background: white;
            padding: 22px;
            border-radius: 10px;
            box-shadow: 0 2px 8px #ddd;
            text-align: center;
        }

        .card img {
            width: 80px;
            height: 80px;
            object-fit: cover;
            border-radius: 50%;
        }

        .card h3 {
            color: #64748b;
        }

        .card h2 {
            color: #2563eb;
            font-size: 30px;
        }

        .section {
            background: white;
            padding: 25px;
            border-radius: 10px;
            margin-bottom: 25px;
            box-shadow: 0 2px 8px #ddd;
        }

        .section h2 {
            color: #172554;
        }

        input {
            width: 100%;
            padding: 12px;
            margin: 8px 0 15px;
            border: 1px solid #cbd5e1;
            border-radius: 6px;
        }

        button, .btn {
            background: #2563eb;
            color: white;
            padding: 11px 18px;
            border: none;
            border-radius: 6px;
            cursor: pointer;
            text-decoration: none;
            display: inline-block;
        }

        button:hover, .btn:hover {
            background: #1d4ed8;
        }

        .delete {
            background: #dc2626;
        }

        .delete:hover {
            background: #b91c1c;
        }

        .edit {
            background: #0f766e;
        }

        .search {
            display: flex;
            gap: 10px;
        }

        .search input {
            flex: 1;
        }

        table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 15px;
        }

        th, td {
            padding: 13px;
            border-bottom: 1px solid #ddd;
            text-align: center;
        }

        th {
            background: #172554;
            color: white;
        }

        .actions {
            display: flex;
            justify-content: center;
            gap: 6px;
        }

        .empty {
            color: #64748b;
            padding: 20px;
        }

        .gallery {
            display: flex;
            gap: 15px;
            margin-bottom: 25px;
        }

        .gallery img {
            width: 33.33%;
            height: 180px;
            object-fit: cover;
            border-radius: 10px;
        }

        footer {
            background: #172554;
            color: white;
            text-align: center;
            padding: 20px;
            margin-top: 30px;
        }

        @media(max-width: 650px) {
            .cards, .gallery {
                flex-direction: column;
            }

            .gallery img {
                width: 100%;
            }

            .container {
                width: 95%;
            }

            table {
                font-size: 12px;
            }

            th, td {
                padding: 7px;
            }

            .actions {
                flex-direction: column;
            }
        }
    </style>
</head>

<body>

<header>
    <h1>🎓 Student Management System</h1>
    <p>Manage Your Student Records Easily</p>
</header>

<div class="banner">
    <div>
        <h2>Welcome to Student Portal</h2>
        <p>Learn | Grow | Achieve</p>
    </div>
</div>

<div class="container">

    <div class="cards">

        <div class="card">
            <img src="https://images.unsplash.com/photo-1523240795612-9a054b0db644?w=300">
            <h3>Total Students</h3>
            <h2>{{ students|length }}</h2>
        </div>

        <div class="card">
            <img src="https://images.unsplash.com/photo-1521737711867-e3b97375f902?w=300">
            <h3>System Status</h3>
            <h2 style="font-size:22px;">Active</h2>
        </div>

    </div>

    <div class="gallery">
        <img src="https://images.unsplash.com/photo-1524178232363-1fb2b075b655?w=600">
        <img src="https://images.unsplash.com/photo-1509062522246-3755977927d7?w=600">
        <img src="https://images.unsplash.com/photo-1427504494785-3a9ca7044f45?w=600">
    </div>

    <div class="section">

        <h2>➕ Add New Student</h2>

        <form action="/add" method="POST">

            <label>Student Name</label>
            <input type="text" name="name"
                   placeholder="Enter student name" required>

            <label>Email Address</label>
            <input type="email" name="email"
                   placeholder="Enter email address" required>

            <label>Department</label>
            <input type="text" name="department"
                   placeholder="Enter department" required>

            <label>Phone Number</label>
            <input type="tel" name="phone"
                   placeholder="Enter phone number" required>

            <button type="submit">Add Student</button>

        </form>

    </div>

    <div class="section">

        <h2>📋 Student Records</h2>

        <form action="/" method="GET" class="search">

            <input type="text" name="search"
                   placeholder="Search student by name"
                   value="{{ search }}">

            <button type="submit">Search</button>

        </form>

        <table>

            <tr>
                <th>ID</th>
                <th>Name</th>
                <th>Email</th>
                <th>Department</th>
                <th>Phone</th>
                <th>Action</th>
            </tr>

            {% for s in records %}

            <tr>
                <td>{{ s.id }}</td>
                <td>{{ s.name }}</td>
                <td>{{ s.email }}</td>
                <td>{{ s.department }}</td>
                <td>{{ s.phone }}</td>

                <td>
                    <div class="actions">

                        <a class="btn edit"
                           href="/edit/{{ s.id }}">Edit</a>

                        <form action="/delete/{{ s.id }}"
                              method="POST"
                              onsubmit="return confirm('Delete this student?')">

                            <button class="delete" type="submit">
                                Delete
                            </button>

                        </form>

                    </div>
                </td>
            </tr>

            {% else %}

            <tr>
                <td colspan="6" class="empty">
                    No student records found.
                </td>
            </tr>

            {% endfor %}

        </table>

    </div>

</div>

<footer>
    <p>🎓 Student Management System | Flask Project</p>
    <p>© 2026 All Rights Reserved</p>
</footer>

</body>
</html>
"""

edit_html = """
<!DOCTYPE html>
<html>
<head>
    <title>Edit Student</title>

    <style>
        body {
            font-family: Arial;
            background: #f1f5f9;
        }

        .box {
            background: white;
            max-width: 400px;
            margin: 50px auto;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 2px 8px #ddd;
        }

        .box img {
            width: 100%;
            height: 160px;
            object-fit: cover;
            border-radius: 8px;
        }

        input {
            width: 95%;
            padding: 12px;
            margin: 10px 0;
        }

        button {
            padding: 12px;
            background: #2563eb;
            color: white;
            border: none;
            cursor: pointer;
        }
    </style>
</head>

<body>

<div class="box">

    <img src="https://images.unsplash.com/photo-1529070538774-1843cb3265df?w=600">

    <h2>Edit Student Details</h2>

    <form method="POST">

        <input name="name" value="{{ s.name }}" required>

        <input type="email" name="email"
               value="{{ s.email }}" required>

        <input name="department"
               value="{{ s.department }}" required>

        <input name="phone"
               value="{{ s.phone }}" required>

        <button type="submit">Update Student</button>

    </form>

    <p><a href="/">Back to Home</a></p>

</div>

</body>
</html>
"""


@app.route('/')
def home():

    search = request.args.get('search', '').strip().lower()

    records = [
        s for s in students
        if search in s['name'].lower()
    ]

    return render_template_string(
        html,
        students=students,
        records=records,
        search=search
    )


@app.route('/add', methods=['POST'])
def add():

    global next_id

    student = {
        'id': next_id,
        'name': request.form['name'].strip(),
        'email': request.form['email'].strip(),
        'department': request.form['department'].strip(),
        'phone': request.form['phone'].strip()
    }

    students.append(student)

    next_id += 1

    return redirect(url_for('home'))


@app.route('/delete/<int:id>', methods=['POST'])
def delete(id):

    global students

    students = [s for s in students if s['id'] != id]

    return redirect(url_for('home'))


@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):

    student = next((s for s in students if s['id'] == id), None)

    if student is None:
        return "Student not found", 404

    if request.method == 'POST':

        student['name'] = request.form['name'].strip()
        student['email'] = request.form['email'].strip()
        student['department'] = request.form['department'].strip()
        student['phone'] = request.form['phone'].strip()

        return redirect(url_for('home'))

    return render_template_string(edit_html, s=student)


if __name__ == "__main__":

    print("Student Management System Started!")

    app.run(debug=True, port=5000)
