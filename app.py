from flask import Flask, render_template, request, redirect
from pymongo import MongoClient
from bson.objectid import ObjectId
import os

app = Flask(__name__)

# MongoDB Atlas connection
client = MongoClient("mongodb+srv://admin:admin123@cluster0.fjfrvui.mongodb.net/?appName=Cluster0")

db = client["studentdb"]
students = db["students"]
@app.route("/")
def index():

    all_students = students.find()

    return render_template("index.html", students=all_students)
@app.route("/add", methods=["GET","POST"])
def add_student():

    if request.method == "POST":

        data = {
            "name": request.form["name"],
            "age": request.form["age"],
            "course": request.form["course"],
            "email": request.form["email"]
        }

        students.insert_one(data)

        return redirect("/")

    return render_template("add_students.html")

@app.route("/delete/<id>")
def delete_student(id):

    students.delete_one({"_id": ObjectId(id)})

    return redirect("/")
@app.route("/update/<id>", methods=["GET","POST"])
def update_student(id):

    student = students.find_one({"_id": ObjectId(id)})

    if request.method == "POST":

        students.update_one(
            {"_id": ObjectId(id)},
            {"$set":{
                "name": request.form["name"],
                "age": request.form["age"],
                "course": request.form["course"],
                "email": request.form["email"]
            }}
        )

        return redirect("/")

    return render_template("update_student.html", student=student)
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)