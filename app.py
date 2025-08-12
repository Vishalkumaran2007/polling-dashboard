from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient
from bson.objectid import ObjectId

# MongoDB connection directly in app.py
Vishal = MongoClient("mongodb+srv://TheLoneWolf:vvk123@cluster0.swwo4kk.mongodb.net/")
db = Vishal["VVK"]
polls = db.polls  # Collection

app = Flask(__name__)

# ---------- DATABASE FUNCTIONS ----------
def create_poll(question, options):
    poll = {
        "question": question,
        "options": [{"text": opt, "votes": 0} for opt in options]
    }
    polls.insert_one(poll)

def get_all_polls():
    return list(polls.find())

def get_poll(poll_id):
    return polls.find_one({"_id": ObjectId(poll_id)})

def vote_poll(poll_id, option_index):
    polls.update_one(
        {"_id": ObjectId(poll_id)},
        {"$inc": {f"options.{option_index}.votes": 1}}
    )

# ---------- ROUTES ----------
@app.route("/")
def home():
    all_polls = get_all_polls()
    return render_template("index.html", polls=all_polls)

@app.route("/poll/<poll_id>", methods=["GET", "POST"])
def poll(poll_id):
    poll_data = get_poll(poll_id)
    if request.method == "POST":
        vote_index = int(request.form["option"])
        vote_poll(poll_id, vote_index)
        return redirect(url_for("results", poll_id=poll_id))
    return render_template("poll.html", poll=poll_data)

@app.route("/results/<poll_id>")
def results(poll_id):
    poll_data = get_poll(poll_id)
    return render_template("results.html", poll=poll_data)

@app.route("/admin", methods=["GET", "POST"])
def admin():
    if request.method == "POST":
        question = request.form["question"]
        options = [opt for opt in request.form.getlist("options") if opt.strip()]
        create_poll(question, options)
        return redirect(url_for("home"))
    return render_template("admin.html")

if __name__ == "__main__":
    app.run(debug=True)
