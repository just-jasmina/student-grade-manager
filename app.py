from flask import Flask, render_template_string, request

app = Flask(__name__)

# List to store student records
students = []

# Route to display the form
@app.route('/')
def index():
    return render_template_string('''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Student Records</title>
    </head>
    <body>
        <h1>Enter Student Records</h1>
        <form method="post">
            <label for="name">Name:</label>
            <input type="text" id="name" name="name"><br><br>
            <label for="grade">Grade:</label>
            <input type="number" id="grade" name="grade"><br><br>
            <button type="submit">Submit</button>
        </form>
    </body>
    </html>
    ''')

# Route to handle form submission
@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    grade = int(request.form['grade'])
    if not name or not grade:
        return render_template_string('''
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Student Records</title>
        </head>
        <body>
            <h1>Enter Student Records</h1>
            <form method="post">
                <label for="name">Name:</label>
                <input type="text" id="name" name="name"><br><br>
                <label for="grade">Grade:</label>
                <input type="number" id="grade" name="grade"><br><br>
                <button type="submit">Submit</button>
            </form>
            <p>Error: Name and grade must be non-empty.</p>
        </body>
        </html>
        ''')
    students.append({'id': len(students) + 1, 'name': name, 'grade': grade})
    return render_template_string('''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Student Records</title>
    </head>
    <body>
        <h1>Student Records</h1>
        <table border="1">
            <tr>
                <th>ID</th>
                <th>Name</th>
                <th>Grade</th>
                <th>Delete</th>
            </tr>
            {% for student in students %}
            <tr>
                <td>{{ student.id }}</td>
                <td>{{ student.name }}</td>
                <td>{{ student.grade }}</td>
                <td><a href="/delete/{{ student.id }}">Delete</a></td>
            </tr>
            {% endfor %}
        </table>
        <p><a href="/">Add another student</a></p>
    </body>
    </html>
    ''', students=students)

# Route to delete a student
@app.route('/delete/<int:id>')
def delete_student(id):
    global students
    students = [student for student in students if student['id'] != id]
    return render_template_string('''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Student Records</title>
    </head>
    <body>
        <h1>Student Records</h1>
        <table border="1">
            <tr>
                <th>ID</th>
                <th>Name</th>
                <th>Grade</th>
                <th>Delete</th>
            </tr>
            {% for student in students %}
            <tr>
                <td>{{ student.id }}</td>
                <td>{{ student.name }}</td>
                <td>{{ student.grade }}</td>
                <td><a href="/delete/{{ student.id }}">Delete</a></td>
            </tr>
            {% endfor %}
        </table>
        <p><a href="/">Add another student</a></p>
    </body>
    </html>
    ''', students=students)

# Route to calculate average grade
@app.route('/average_grade')
def average_grade():
    if not students:
        return render_template_string('''
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Student Records</title>
        </head>
        <body>
            <h1>Student Records</h1>
            <table border="1">
                <tr>
                    <th>ID</th>
                    <th>Name</th>
                    <th>Grade</th>
                    <th>Delete</th>
                </tr>
                {% for student in students %}
                <tr>
                    <td>{{ student.id }}</td>
                    <td>{{ student.name }}</td>
                    <td>{{ student.grade }}</td>
                    <td><a href="/delete/{{ student.id }}">Delete</a></td>
                </tr>
                {% endfor %}
            </table>
            <p>No students registered.</p>
        </body>
        </html>
        ''')
    total_grade = sum(student['grade'] for student in students)
    average_grade = total_grade / len(students)
    return render_template_string('''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Student Records</title>
    </head>
    <body>
        <h1>Student Records</h1>
        <table border="1">
            <tr>
                <th>ID</th>
                <th>Name</th>
                <th>Grade</th>
                <th>Delete</th>
            </tr>
            {% for student in students %}
            <tr>
                <td>{{ student.id }}</td>
                <td>{{ student.name }}</td>
                <td>{{ student.grade }}</td>
                <td><a href="/delete/{{ student.id }}">Delete</a></td>
            </tr>
            {% endfor %}
        </table>
        <p>Average grade: {{ average_grade }}</p>
    </body>
    </html>
    ''', average_grade=average_grade)

# Route to find student with highest grade
@app.route('/highest_grade')
def highest_grade():
    if not students:
        return render_template_string('''
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Student Records</title>
        </head>
        <body>
            <h1>Student Records</h1>
            <table border="1">
                <tr>
                    <th>ID</th>
                    <th>Name</th>
                    <th>Grade</th>
                    <th>Delete</th>
                </tr>
                {% for student in students %}
                <tr>
                    <td>{{ student.id }}</td>
                    <td>{{ student.name }}</td>
                    <td>{{ student.grade }}</td>
                    <td><a href="/delete/{{ student.id }}">Delete</a></td>
                </tr>
                {% endfor %}
            </table>
            <p>No students registered.</p>
        </body>
        </html>
        ''')
    highest_grade = max(student['grade'] for student in students)
    return render_template_string('''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Student Records</title>
    </head>
    <body>
        <h1>Student Records</h1>
        <table border="1">
            <tr>
                <th>ID</th>
                <th>Name</th>
                <th>Grade</th>
                <th>Delete</th>
            </tr>
            {% for student in students %}
            <tr>
                <td>{{ student.id }}</td>
                <td>{{ student.name }}</td>
                <td>{{ student.grade }}</td>
                <td><a href="/delete/{{ student.id }}">Delete</a></td>
            </tr>
            {% endfor %}
        </table>
        <p>Student with highest grade: {{ highest_grade }}</p>
    </body>
    </html>
    ''', highest_grade=highest_grade)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
