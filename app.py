from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///students.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

class Student(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(120), nullable = False)
    age = db.Column(db.Integer, nullable = False)
    course = db.Column(db.String(120), nullable = False)
    

with app.app_context():
    db.create_all()
    

@app.route("/add", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        n = request.form.get("name", "").strip()
        a = request.form.get("age", "").strip()
        c = request.form.get("course", "").strip()
        if n and a.isdigit() and c:
            db.session.add(Student(name = n, age = int(a), course = c))
            db.session.commit()
            return redirect(url_for("view_students"))
    
    return render_template("add_student.html")
    
@app.route("/view")
def view_students():
    students = Student.query.order_by(Student.id.desc()).all()
    return render_template("view_students.html", students = students)

@app.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    s = Student.query.get_or_404(student_id)
    db.session.delete(s)
    db.session.commit()
    return redirect(url_for("view_students"))            


@app.route("/")
def home():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug = True)