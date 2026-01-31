from fastapi import FastAPI, APIRouter, HTTPException, Query
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field, ConfigDict
from typing import List, Optional
from datetime import datetime, timezone

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Create the main app
app = FastAPI()
api_router = APIRouter(prefix="/api")

# Models
class ServiceCategory(BaseModel):
    model_config = ConfigDict(extra="ignore")
    serviceCategoryId: str
    serviceName: str
    serviceSlug: str
    serviceIcon: str
    isActive: bool = True
    createdAt: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class Worker(BaseModel):
    model_config = ConfigDict(extra="ignore")
    workerId: str
    fullName: str
    profilePhotoUrl: str
    serviceCategoryId: str
    phoneNumber: str
    whatsappNumber: str
    address: str
    area: str
    city: str
    experienceYears: int
    jobsCompleted: int = 0
    averageRating: float = 0.0
    totalReviews: int = 0
    verifiedStatus: bool = False
    availabilityStatus: bool = True
    createdAt: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class Review(BaseModel):
    model_config = ConfigDict(extra="ignore")
    reviewId: str
    workerId: str
    rating: int = Field(ge=1, le=5)
    reviewText: str
    reviewerName: str
    createdAt: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class ReviewCreate(BaseModel):
    rating: int = Field(ge=1, le=5)
    reviewText: str
    reviewerName: str

# Routes
@api_router.get("/")
async def root():
    return {"message": "Omerga Digital API"}

@api_router.get("/service-categories", response_model=List[ServiceCategory])
async def get_service_categories():
    categories = await db.service_categories.find({"isActive": True}, {"_id": 0}).to_list(100)
    for cat in categories:
        if isinstance(cat.get('createdAt'), str):
            cat['createdAt'] = datetime.fromisoformat(cat['createdAt'])
    return categories

@api_router.get("/workers", response_model=List[Worker])
async def get_workers(
    categoryId: Optional[str] = Query(None),
    city: Optional[str] = Query(None),
    area: Optional[str] = Query(None),
    search: Optional[str] = Query(None)
):
    query = {"availabilityStatus": True}
    
    if categoryId:
        query["serviceCategoryId"] = categoryId
    if city:
        query["city"] = {"$regex": city, "$options": "i"}
    if area:
        query["area"] = {"$regex": area, "$options": "i"}
    if search:
        query["$or"] = [
            {"fullName": {"$regex": search, "$options": "i"}},
            {"address": {"$regex": search, "$options": "i"}}
        ]
    
    workers = await db.workers.find(query, {"_id": 0}).to_list(100)
    for worker in workers:
        if isinstance(worker.get('createdAt'), str):
            worker['createdAt'] = datetime.fromisoformat(worker['createdAt'])
    return workers

@api_router.get("/workers/{workerId}", response_model=Worker)
async def get_worker_detail(workerId: str):
    worker = await db.workers.find_one({"workerId": workerId}, {"_id": 0})
    if not worker:
        raise HTTPException(status_code=404, detail="Worker not found")
    if isinstance(worker.get('createdAt'), str):
        worker['createdAt'] = datetime.fromisoformat(worker['createdAt'])
    return worker

@api_router.get("/workers/{workerId}/reviews", response_model=List[Review])
async def get_worker_reviews(workerId: str):
    reviews = await db.reviews.find({"workerId": workerId}, {"_id": 0}).sort("createdAt", -1).to_list(100)
    for review in reviews:
        if isinstance(review.get('createdAt'), str):
            review['createdAt'] = datetime.fromisoformat(review['createdAt'])
    return reviews

@api_router.post("/workers/{workerId}/reviews", response_model=Review)
async def create_review(workerId: str, review_input: ReviewCreate):
    import uuid
    
    # Check if worker exists
    worker = await db.workers.find_one({"workerId": workerId})
    if not worker:
        raise HTTPException(status_code=404, detail="Worker not found")
    
    # Create review
    review = Review(
        reviewId=str(uuid.uuid4()),
        workerId=workerId,
        **review_input.model_dump()
    )
    
    review_doc = review.model_dump()
    review_doc['createdAt'] = review_doc['createdAt'].isoformat()
    await db.reviews.insert_one(review_doc)
    
    # Update worker ratings
    reviews = await db.reviews.find({"workerId": workerId}).to_list(1000)
    avg_rating = sum(r['rating'] for r in reviews) / len(reviews)
    total_reviews = len(reviews)
    
    await db.workers.update_one(
        {"workerId": workerId},
        {"$set": {"averageRating": round(avg_rating, 1), "totalReviews": total_reviews}}
    )
    
    return review

app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()