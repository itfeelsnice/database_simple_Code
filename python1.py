
import sqlite3
from flask import Flask, render_template, redirect, session, request

start1 = Flask(__name__)


@start1.route("/", methods=["GET", "POST"])
def function1():
    if request.method == "POST":
        username = request.form["inpvalue"]
        create_db = sqlite3.connect("database1.db")
        execute1 = create_db.cursor()
        execute1.execute( """CREATE TABLE IF NOT EXISTS table1
                        (first INTEGER PRIMARY KEY, 
                        username1 TEXT)""")

        execute1.execute("INSERT INTO table1 (username1) VALUES  (?) ", (username,))

        create_db.commit()
        create_db.close()
        if len(username.strip()) > 0:
            return render_template("html1.html", value1 = "the value have entered our database")
        else:
            return render_template("html1.html", value1 = "the value didnt enter our database")
    return render_template("html1.html")

start1.run(debug=True)



