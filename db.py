from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")

db = client.social_saver

collection = db.links


def save_link(data):

    if collection.find_one({"link": data["link"]}):
        return False

    collection.insert_one(data)

    return True


def get_links():

    return list(collection.find({}, {"_id": 0}))


def search_links(query):

    return list(collection.find({

        "$or": [

            {"caption": {"$regex": query, "$options": "i"}},

            {"summary": {"$regex": query, "$options": "i"}},

            {"category": {"$regex": query, "$options": "i"}}

        ]

    }, {"_id": 0}))
