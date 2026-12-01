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
        <form method="post" action="/submit">
            <label for="name">Name:</label>
            <input type="text" id="name" name="name" required><br><br>
            <label for="grade">Grade:</label>
            <input type="number" id="grade" name="grade" step="1" required><br><br>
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
    students.append({'name': name, 'grade': grade})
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
                <th>Name</th>
                <th>Grade</th>
            </tr>
            {% for student in students %}
            <tr>
                <td>{{ student.name }}</td>
                <td>{{ student.grade }}</td>
            </tr>
            {% endfor %}
        </table>
        <p><a href="/">Add another student</a></p>
    </body>
    </html>
    ''', students=students)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
