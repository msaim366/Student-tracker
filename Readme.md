# Student Tracker (Flask + SQLAlchemy)

A minimal web app to track students (name, age, course) using Flask, SQLAlchemy, and SQLite.  
Built to demonstrate backend fundamentals, templating, and basic styling.

## Features
- Add students (Create)
- List students (Read)
- Delete students (Delete)
- Bootstrap-styled UI with a base layout

## Tech Stack
- Python 3.11+  
- Flask, Flask-SQLAlchemy, SQLite  
- HTML + Jinja templates, Bootstrap 5

## Project Structure

   StudentTracker/
   ├─ app.py
   ├─ requirements.txt
   ├─ README.md
   ├─ .gitignore
   ├─ templates/
   │ ├─ base.html
   │ ├─ index.html
   │ ├─ add_student.html
   │ └─ view_students.html
   └─ instance/ # created at runtime for SQLite DB (ignored by git)


## Getting Started

```bash
# clone
git clone https://github.com/<your-username>/student-tracker.git
cd student-tracker

# create & activate venv (Windows)
python -m venv env
.\env\Scripts\activate

# install deps
pip install -r requirements.txt

# run
python app.py
# visit http://127.0.0.1:5000
