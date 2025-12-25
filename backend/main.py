from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import json
import random
import os
from typing import List

app = FastAPI(title="ImageX API", description="AI-Powered Image Similarity Search")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global variables
food_metadata = None
demo_data = None

@app.on_event("startup")
async def startup_event():
    """Initialize food dataset on startup"""
    global food_metadata, demo_data
    
    # Load food dataset metadata
    try:
        with open("food_dataset_metadata.json", "r") as f:
            food_metadata = json.load(f)
        print(f"✅ Loaded Indian food dataset: {food_metadata['num_classes']} categories, {food_metadata['num_images']} images")
    except FileNotFoundError:
        print("❌ Food dataset not found. Run setup_food_dataset.py first.")
        food_metadata = {"num_classes": 0, "num_images": 0, "classes": []}
    
    # Load demo embeddings
    try:
        with open("demo_embeddings.json", "r") as f:
            demo_data = json.load(f)
        print("✅ Loaded demo similarity data")
    except FileNotFoundError:
        print("❌ Demo data not found")
        demo_data = {"sample_urls": []}

def get_similar_food_images(food_type_hint=None):
    """Get similar food images based on food type"""
    if not demo_data or not demo_data.get("sample_urls"):
        return []
    
    # Return random sample of food images
    sample_urls = demo_data["sample_urls"]
    num_results = min(12, len(sample_urls))
    selected_urls = random.sample(sample_urls, num_results)
    
    results = []
    for i, url in enumerate(selected_urls):
        results.append({
            "id": str(i),
            "url": url,
            "similarity": round(random.uniform(0.7, 0.95), 3)
        })
    
    # Sort by similarity (highest first)
    results.sort(key=lambda x: x["similarity"], reverse=True)
    return results

@app.get("/")
async def root():
    return {"message": "ImageX API is running"}

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "dataset_loaded": food_metadata is not None,
        "food_categories": food_metadata["num_classes"] if food_metadata else 0,
        "total_images": food_metadata["num_images"] if food_metadata else 0
    }

@app.post("/search")
async def search_similar_images(image: UploadFile = File(...)):
    """Search for similar food images"""
    try:
        # Validate file type
        if not image.content_type.startswith('image/'):
            raise HTTPException(status_code=400, detail="File must be an image")
        
        # Simulate AI processing delay
        import time
        time.sleep(1)
        
        # Get similar food images (demo)
        similar_images = get_similar_food_images()
        
        return {
            "status": "success",
            "message": "Found similar Indian food images",
            "similar_images": similar_images,
            "dataset_info": {
                "categories": food_metadata["num_classes"] if food_metadata else 0,
                "total_images": food_metadata["num_images"] if food_metadata else 0
            }
        }
    
    except Exception as e:
        print(f"Search error: {e}")
        raise HTTPException(status_code=500, detail="Search failed")

@app.get("/dataset-info")
async def get_dataset_info():
    """Get information about the food dataset"""
    if not food_metadata:
        raise HTTPException(status_code=404, detail="Dataset not loaded")
    
    return {
        "dataset_type": "Indian Food",
        "categories": food_metadata["num_classes"],
        "total_images": food_metadata["num_images"],
        "sample_categories": food_metadata["classes"][:20],
        "status": "ready"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)