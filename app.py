import uuid
from flask import Flask, request, redirect, url_for, render_template_string
from grades import calculate_average, get_highest_grade, is_valid_grade, get_status

app = Flask(__name__)
students = []

PAGE = """<!doctype html>
<html><head><meta charset="utf-8"><title>Student Grade Manager</title>
<style>body{font-family:sans-serif;max-width:700px;margin:40px auto}
table{width:100%;border-collapse:collapse}td,th{border:1px solid #ccc;padding:6px}
.error{color:red}</style></head><body>
<h1>Student Grade Manager</h1>
{% if error %}<p class="error">{{ error }}</p>{% endif %}
<form method="post" action="{{ url_for('add_student') }}">
  <input name="name" placeholder="Name" required>
  <input name="grade" placeholder="Grade 0-100" required>
  <button type="submit">Add</button>
</form>
<h2>Statistics</h2>
<p>Students: {{ count }} | Average: {{ "%.2f"|format(average) }} |
Highest: {{ highest }} | Passed: {{ passed }} | Failed: {{ failed }}</p>
<table><tr><th>Name</th><th>Grade</th><th>Status</th><th></th></tr>
{% for s in students %}
<tr><td>{{ s.name }}</td><td>{{ s.grade }}</td><td>{{ s.status }}</td>
<td><form method="post" action="{{ url_for('delete_student', student_id=s.id) }}">
<button type="submit">Delete</button></form></td></tr>
{% endfor %}
</table></body></html>"""


def render(error=None):
    grades = [s["grade"] for s in students]
    rows = [dict(s, status=get_status(s["grade"])) for s in students]
    passed = sum(1 for g in grades if get_status(g) == "Passed")
    return render_template_string(
        PAGE, students=rows, error=error, count=len(students),
        average=calculate_average(grades), highest=get_highest_grade(grades),
        passed=passed, failed=len(grades) - passed,
    )


@app.route("/")
def index():
    return render()


@app.route("/add", methods=["POST"])
def add_student():
    name = request.form.get("name", "").strip()
    try:
        grade = int(request.form.get("grade", "").strip())
    except ValueError:
        grade = None
    if not name or grade is None or not is_valid_grade(grade):
        return render("Enter a name and a whole-number grade from 0 to 100."), 400
    students.append({"id": uuid.uuid4().hex, "name": name, "grade": grade})
    return redirect(url_for("index"))


@app.route("/delete/<student_id>", methods=["POST"])
def delete_student(student_id):
    students[:] = [s for s in students if s["id"] != student_id]
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
