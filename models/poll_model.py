from pymongo import MongoClient
from bson.objectid import ObjectId

# MongoDB connection
Vishal = MongoClient("mongodb+srv://TheLoneWolf:vvk123@cluster0.swwo4kk.mongodb.net/")
db = Vishal["VVK"]
polls = db.polls  # Collection

# Create a new poll
def create_poll(question, options):
    poll = {
        "question": question,
        "options": [{"text": opt, "votes": 0} for opt in options]
    }
    polls.insert_one(poll)

# Get all polls
def get_all_polls():
    return list(polls.find())

# Get a specific poll by ID
def get_poll(poll_id):
    return polls.find_one({"_id": ObjectId(poll_id)})

# Increment vote count for a specific option
def vote_poll(poll_id, option_index):
    polls.update_one(
        {"_id": ObjectId(poll_id)},
        {"$inc": {f"options.{option_index}.votes": 1}}
    )
