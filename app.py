from flask import Flask, render_template, request, redirect, flash
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.secret_key = "supersecretkey"

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///employee.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

class Employee(db.Model):
    sno = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    email = db.Column(db.String(200), nullable=False)

with app.app_context():
    db.create_all()

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]

        employee = Employee(name=name, email=email)
        db.session.add(employee)
        db.session.commit()

        flash("Employee added successfully!")
        return redirect("/")

    allemployee = Employee.query.all()
    return render_template("index.html", allemployee=allemployee)

@app.route("/update/<int:sno>", methods=["GET", "POST"])
def update(sno):
    employee = Employee.query.get_or_404(sno)

    if request.method == "POST":
        employee.name = request.form["name"]
        employee.email = request.form["email"]
        db.session.commit()

        flash("Employee updated successfully!")
        return redirect("/")

    return render_template("update.html", employee=employee)

@app.route("/delete/<int:sno>")
def delete(sno):
    employee = Employee.query.get_or_404(sno)
    db.session.delete(employee)
    db.session.commit()

    flash("Employee deleted successfully!")
    return redirect("/")

@app.route("/list")
def list():
    courses = ["Python", "JavaScript", "Java", "C++", "Ruby"]
    return render_template("list.html", all=courses)

if __name__ == "__main__":
    app.run(debug=True)
