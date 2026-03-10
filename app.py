import os
from flask import Flask, render_template, request, redirect
from pymongo import MongoClient
from bson.objectid import ObjectId

app = Flask(__name__)

# MongoDB connection
client = MongoClient("mongodb+srv://swetha:Swetha.1234@cluster.u90lh71.mongodb.net/?appName=Cluster")
db = client["college"]
students = db["students"]

# Home Page
@app.route("/")
def home():
    data = students.find()
    return render_template("view.html", data=data)

# Add Student Page
@app.route("/add")
def add():
    return render_template("add.html")

# Insert Student
@app.route("/insert", methods=["POST"])
def insert():

    name = request.form["name"]
    roll = request.form["roll"]
    branch = request.form["branch"]

    students.insert_one({
        "name": name,
        "roll": roll,
        "branch": branch
    })

    return redirect("/")

# Delete Student
@app.route("/delete/<id>")
def delete(id):

    students.delete_one({"_id": ObjectId(id)})

    return redirect("/")

# Update Page
@app.route("/update/<id>")
def update(id):

    student = students.find_one({"_id": ObjectId(id)})

    return render_template("update.html", student=student)

# Update Student Data
@app.route("/edit/<id>", methods=["POST"])
def edit(id):

    name = request.form["name"]
    roll = request.form["roll"]
    branch = request.form["branch"]

    students.update_one(
        {"_id": ObjectId(id)},
        {"$set": {
            "name": name,
            "roll": roll,
            "branch": branch
        }}
    )

    return redirect("/")


if __name__ == "__main__":
    # app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
    app.run(host="0.0.0.0", debug=True)