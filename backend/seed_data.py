import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv
from pathlib import Path
from datetime import datetime, timezone

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

async def seed_database():
    # Clear existing data
    await db.service_categories.delete_many({})
    await db.workers.delete_many({})
    await db.reviews.delete_many({})
    
    print("Cleared existing data...")
    
    # Service Categories
    categories = [
        {"serviceCategoryId": "cat_plumber", "serviceName": "Plumber", "serviceSlug": "plumber", "serviceIcon": "Wrench", "isActive": True, "createdAt": datetime.now(timezone.utc).isoformat()},
        {"serviceCategoryId": "cat_electrician", "serviceName": "Electrician", "serviceSlug": "electrician", "serviceIcon": "Zap", "isActive": True, "createdAt": datetime.now(timezone.utc).isoformat()},
        {"serviceCategoryId": "cat_carpenter", "serviceName": "Carpenter", "serviceSlug": "carpenter", "serviceIcon": "Hammer", "serviceIcon": "Hammer", "isActive": True, "createdAt": datetime.now(timezone.utc).isoformat()},
        {"serviceCategoryId": "cat_painter", "serviceName": "Painter", "serviceSlug": "painter", "serviceIcon": "PaintRoller", "isActive": True, "createdAt": datetime.now(timezone.utc).isoformat()},
        {"serviceCategoryId": "cat_beauty", "serviceName": "Beauty Services", "serviceSlug": "beauty-services", "serviceIcon": "Scissors", "isActive": True, "createdAt": datetime.now(timezone.utc).isoformat()},
        {"serviceCategoryId": "cat_tech", "serviceName": "Tech Repair", "serviceSlug": "tech-repair", "serviceIcon": "Smartphone", "isActive": True, "createdAt": datetime.now(timezone.utc).isoformat()}
    ]
    
    await db.service_categories.insert_many(categories)
    print(f"Inserted {len(categories)} service categories")
    
    # Workers
    workers = [
        # Plumbers
        {"workerId": "w001", "fullName": "Rajesh Patil", "profilePhotoUrl": "https://images.unsplash.com/photo-1699860777054-13e8d1d6245a?crop=entropy&cs=srgb&fm=jpg&q=85", "serviceCategoryId": "cat_plumber", "phoneNumber": "+919876543210", "whatsappNumber": "919876543210", "address": "Shop No 12, MG Road", "area": "MG Road", "city": "Omerga", "experienceYears": 8, "jobsCompleted": 145, "averageRating": 4.7, "totalReviews": 32, "verifiedStatus": True, "availabilityStatus": True, "createdAt": datetime.now(timezone.utc).isoformat()},
        {"workerId": "w002", "fullName": "Suresh Kumar", "profilePhotoUrl": "https://images.unsplash.com/photo-1671450960874-0903baf942c5?crop=entropy&cs=srgb&fm=jpg&q=85", "serviceCategoryId": "cat_plumber", "phoneNumber": "+919876543211", "whatsappNumber": "919876543211", "address": "Near Bus Stand", "area": "Bus Stand", "city": "Omerga", "experienceYears": 5, "jobsCompleted": 98, "averageRating": 4.5, "totalReviews": 18, "verifiedStatus": True, "availabilityStatus": True, "createdAt": datetime.now(timezone.utc).isoformat()},
        
        # Electricians
        {"workerId": "w003", "fullName": "Amit Deshmukh", "profilePhotoUrl": "https://images.unsplash.com/photo-1631513497648-a79a6d32ed9e?crop=entropy&cs=srgb&fm=jpg&q=85", "serviceCategoryId": "cat_electrician", "phoneNumber": "+919876543212", "whatsappNumber": "919876543212", "address": "Station Road", "area": "Station Road", "city": "Omerga", "experienceYears": 10, "jobsCompleted": 210, "averageRating": 4.9, "totalReviews": 45, "verifiedStatus": True, "availabilityStatus": True, "createdAt": datetime.now(timezone.utc).isoformat()},
        {"workerId": "w004", "fullName": "Prakash Jadhav", "profilePhotoUrl": "https://images.unsplash.com/photo-1631513497662-ea3733fda344?crop=entropy&cs=srgb&fm=jpg&q=85", "serviceCategoryId": "cat_electrician", "phoneNumber": "+919876543213", "whatsappNumber": "919876543213", "address": "Market Area", "area": "Market Area", "city": "Omerga", "experienceYears": 6, "jobsCompleted": 132, "averageRating": 4.6, "totalReviews": 28, "verifiedStatus": False, "availabilityStatus": True, "createdAt": datetime.now(timezone.utc).isoformat()},
        
        # Carpenters
        {"workerId": "w005", "fullName": "Mahesh Shinde", "profilePhotoUrl": "https://images.unsplash.com/photo-1699860777054-13e8d1d6245a?crop=entropy&cs=srgb&fm=jpg&q=85", "serviceCategoryId": "cat_carpenter", "phoneNumber": "+919876543214", "whatsappNumber": "919876543214", "address": "Ganesh Nagar", "area": "Ganesh Nagar", "city": "Omerga", "experienceYears": 12, "jobsCompleted": 176, "averageRating": 4.8, "totalReviews": 41, "verifiedStatus": True, "availabilityStatus": True, "createdAt": datetime.now(timezone.utc).isoformat()},
        {"workerId": "w006", "fullName": "Ravi Bhosale", "profilePhotoUrl": "https://images.unsplash.com/photo-1671450960874-0903baf942c5?crop=entropy&cs=srgb&fm=jpg&q=85", "serviceCategoryId": "cat_carpenter", "phoneNumber": "+919876543215", "whatsappNumber": "919876543215", "address": "Shivaji Chowk", "area": "Shivaji Chowk", "city": "Omerga", "experienceYears": 7, "jobsCompleted": 89, "averageRating": 4.4, "totalReviews": 22, "verifiedStatus": True, "availabilityStatus": True, "createdAt": datetime.now(timezone.utc).isoformat()},
        
        # Painters
        {"workerId": "w007", "fullName": "Ganesh Pawar", "profilePhotoUrl": "https://images.unsplash.com/photo-1631513497648-a79a6d32ed9e?crop=entropy&cs=srgb&fm=jpg&q=85", "serviceCategoryId": "cat_painter", "phoneNumber": "+919876543216", "whatsappNumber": "919876543216", "address": "College Road", "area": "College Road", "city": "Omerga", "experienceYears": 9, "jobsCompleted": 154, "averageRating": 4.7, "totalReviews": 36, "verifiedStatus": True, "availabilityStatus": True, "createdAt": datetime.now(timezone.utc).isoformat()},
        {"workerId": "w008", "fullName": "Santosh Kale", "profilePhotoUrl": "https://images.unsplash.com/photo-1631513497662-ea3733fda344?crop=entropy&cs=srgb&fm=jpg&q=85", "serviceCategoryId": "cat_painter", "phoneNumber": "+919876543217", "whatsappNumber": "919876543217", "address": "Nagar Road", "area": "Nagar Road", "city": "Omerga", "experienceYears": 4, "jobsCompleted": 67, "averageRating": 4.3, "totalReviews": 15, "verifiedStatus": False, "availabilityStatus": True, "createdAt": datetime.now(timezone.utc).isoformat()},
        
        # Beauty Services
        {"workerId": "w009", "fullName": "Priya Kulkarni", "profilePhotoUrl": "https://images.unsplash.com/photo-1699860777054-13e8d1d6245a?crop=entropy&cs=srgb&fm=jpg&q=85", "serviceCategoryId": "cat_beauty", "phoneNumber": "+919876543218", "whatsappNumber": "919876543218", "address": "Fashion Street", "area": "Fashion Street", "city": "Omerga", "experienceYears": 6, "jobsCompleted": 234, "averageRating": 4.9, "totalReviews": 58, "verifiedStatus": True, "availabilityStatus": True, "createdAt": datetime.now(timezone.utc).isoformat()},
        {"workerId": "w010", "fullName": "Sneha Deshpande", "profilePhotoUrl": "https://images.unsplash.com/photo-1671450960874-0903baf942c5?crop=entropy&cs=srgb&fm=jpg&q=85", "serviceCategoryId": "cat_beauty", "phoneNumber": "+919876543219", "whatsappNumber": "919876543219", "address": "MG Road", "area": "MG Road", "city": "Omerga", "experienceYears": 5, "jobsCompleted": 187, "averageRating": 4.8, "totalReviews": 42, "verifiedStatus": True, "availabilityStatus": True, "createdAt": datetime.now(timezone.utc).isoformat()},
        
        # Tech Repair
        {"workerId": "w011", "fullName": "Rohit Sawant", "profilePhotoUrl": "https://images.unsplash.com/photo-1631513497648-a79a6d32ed9e?crop=entropy&cs=srgb&fm=jpg&q=85", "serviceCategoryId": "cat_tech", "phoneNumber": "+919876543220", "whatsappNumber": "919876543220", "address": "Tech Plaza", "area": "Tech Plaza", "city": "Omerga", "experienceYears": 7, "jobsCompleted": 298, "averageRating": 4.6, "totalReviews": 67, "verifiedStatus": True, "availabilityStatus": True, "createdAt": datetime.now(timezone.utc).isoformat()},
        {"workerId": "w012", "fullName": "Anil More", "profilePhotoUrl": "https://images.unsplash.com/photo-1631513497662-ea3733fda344?crop=entropy&cs=srgb&fm=jpg&q=85", "serviceCategoryId": "cat_tech", "phoneNumber": "+919876543221", "whatsappNumber": "919876543221", "address": "Station Road", "area": "Station Road", "city": "Omerga", "experienceYears": 4, "jobsCompleted": 156, "averageRating": 4.5, "totalReviews": 31, "verifiedStatus": False, "availabilityStatus": True, "createdAt": datetime.now(timezone.utc).isoformat()}
    ]
    
    await db.workers.insert_many(workers)
    print(f"Inserted {len(workers)} workers")
    
    # Sample Reviews
    reviews = [
        {"reviewId": "r001", "workerId": "w001", "rating": 5, "reviewText": "Excellent service! Fixed the leak quickly.", "reviewerName": "Ramesh S.", "createdAt": datetime.now(timezone.utc).isoformat()},
        {"reviewId": "r002", "workerId": "w001", "rating": 4, "reviewText": "Good work, but took little longer than expected.", "reviewerName": "Sunita K.", "createdAt": datetime.now(timezone.utc).isoformat()},
        {"reviewId": "r003", "workerId": "w003", "rating": 5, "reviewText": "Very professional and knowledgeable.", "reviewerName": "Vikram P.", "createdAt": datetime.now(timezone.utc).isoformat()},
        {"reviewId": "r004", "workerId": "w003", "rating": 5, "reviewText": "Best electrician in Omerga!", "reviewerName": "Meera D.", "createdAt": datetime.now(timezone.utc).isoformat()},
        {"reviewId": "r005", "workerId": "w005", "rating": 5, "reviewText": "Beautiful furniture work. Highly recommended.", "reviewerName": "Anil J.", "createdAt": datetime.now(timezone.utc).isoformat()},
        {"reviewId": "r006", "workerId": "w009", "rating": 5, "reviewText": "Amazing makeup skills! Made my day special.", "reviewerName": "Kavita M.", "createdAt": datetime.now(timezone.utc).isoformat()}
    ]
    
    await db.reviews.insert_many(reviews)
    print(f"Inserted {len(reviews)} reviews")
    
    print("\n✅ Database seeded successfully!")
    client.close()

if __name__ == "__main__":
    asyncio.run(seed_database())