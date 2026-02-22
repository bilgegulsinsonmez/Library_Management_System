
from pymongo import MongoClient
from datetime import datetime

# MongoDB bağlantısı
client = MongoClient("mongodb://localhost:27017/")
db = client["library_reviews"]
collection = db["book_reviews"]

def add_review(book_id, student_id, review_text, rating, date=None):
    """Kitap yorumu ekler."""
    if date is None:
        date = datetime.today().strftime('%Y-%m-%d')
    review = {
        "book_id": book_id,
        "student_id": student_id,
        "review_text": review_text,
        "rating": rating,
        "date": date
    }
    collection.insert_one(review)
    print("Review inserted successfully.")

def get_all_reviews():
    """Tüm yorumları listeler."""
    return list(collection.find())
