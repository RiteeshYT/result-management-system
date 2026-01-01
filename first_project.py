from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)
@app.route("/")
def home():
    return render_template("home.html")

@app.route("/teachers")
def teachers(): #creating database
        connect = sqlite3.connect("C:\\Users\\ritee\\OneDrive\\Desktop\\final\\database.db")
        cursor = connect.cursor()

        cursor.execute("""
          CREATE TABLE IF NOT EXISTS students(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                roll INTEGER UNIQUE,
                sub1 INTEGER,
                sub2 INTEGER,
                sub3 INTEGER,
                sub4 INTEGER,
                sub5 INTEGER,
                total INTEGER,
                percentage REAL,
                grade TEXT,
                result TEXT
                )
                """)

        connect.commit()
        connect.close() 
        return render_template("teachers.html")

@app.route("/student")
def students():  #student panel
    return render_template("student.html")

@app.route("/save", methods = ["POST"])
def save():   #saving data in database
    name = request.form["name"]
    roll = int(request.form["rollnumber"])
    s1 = int(request.form["sub1"])
    s2 = int(request.form["sub2"])
    s3 = int(request.form["sub3"])
    s4 = int(request.form["sub4"])
    s5 = int(request.form["sub5"])

    subjects = [s1, s2, s3, s4, s5]

    for m in subjects:
        if m < 0 or m > 100:
            return "Marks must be between 0 and 100 only!"     

    
    total = sum(subjects)
    percentage = total / 5

    
    if any(m < 40 for m in subjects):
        result = "Fail"
    else:
        result = "Pass"
    
    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:        #Grade system
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 50:
        grade = "D"
    elif percentage >= 40:
        grade = "E"
    else:
        grade = "F"

    connect = sqlite3.connect("C:\\Users\\ritee\\OneDrive\\Desktop\\final\\database.db")
    cursor = connect.cursor()

    try:
        cursor.execute("""
        INSERT INTO students(name, roll, sub1, sub2, sub3, sub4, sub5,
        total, percentage, grade, result)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (name, roll, s1, s2, s3, s4, s5, total, percentage, grade, result))

        connect.commit()
    except sqlite3.IntegrityError:
        return "Roll number already exists! Try another one."
    finally:
        connect.close()

    return "Result saved successfully!"


@app.route("/search", methods = ["POST"])
def search(): #searching
    roll = request.form["roll"]
    connect = sqlite3.connect("C:\\Users\\ritee\\OneDrive\\Desktop\\final\\database.db")
    cursor = connect.execute("SELECT * FROM students WHERE roll = ?", (roll,))
    student = cursor.fetchone()
    connect.close()
    if student:
        return render_template("result.html", student=student)
    else:   
        return "No student found with that roll number" 

if __name__ == "__main__":
    app.run(debug=True)



