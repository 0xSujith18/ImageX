#!/usr/bin/env python3
"""
Simplified ImageX training script for food dataset
"""
import os
import json
import random
from pathlib import Path

def collect_food_dataset(dataset_path="dataset"):
    """Collect food images and create metadata"""
    food_classes = []
    image_paths = []
    
    dataset_dir = Path(dataset_path)
    if not dataset_dir.exists():
        print(f"Dataset directory '{dataset_path}' not found!")
        return [], []
    
    for class_dir in dataset_dir.iterdir():
        if class_dir.is_dir():
            class_name = class_dir.name
            food_classes.append(class_name)
            
            # Find images in class directory
            for img_file in class_dir.glob("*.jpg"):
                image_paths.append(str(img_file))
            for img_file in class_dir.glob("*.png"):
                image_paths.append(str(img_file))
    
    return food_classes, image_paths

def create_food_index(dataset_path="dataset"):
    """Create a simple food image index for the search engine"""
    
    print("🍛 Analyzing Indian Food Dataset...")
    
    food_classes, image_paths = collect_food_dataset(dataset_path)
    
    print(f"Found {len(food_classes)} food categories:")
    for i, food_class in enumerate(food_classes[:10]):  # Show first 10
        print(f"  {i+1}. {food_class.replace('_', ' ').title()}")
    
    if len(food_classes) > 10:
        print(f"  ... and {len(food_classes) - 10} more categories")
    
    print(f"Total images: {len(image_paths)}")
    
    # Create metadata for the search engine
    metadata = {
        "dataset_type": "indian_food",
        "num_classes": len(food_classes),
        "num_images": len(image_paths),
        "classes": food_classes,
        "sample_images": image_paths[:50] if len(image_paths) > 50 else image_paths
    }
    
    # Save metadata
    with open("food_dataset_metadata.json", "w") as f:
        json.dump(metadata, f, indent=2)
    
    print("✅ Food dataset metadata created!")
    print("📁 Saved as: food_dataset_metadata.json")
    
    return metadata

def create_demo_embeddings():
    """Create demo embeddings for the food dataset"""
    import random
    
    # Load metadata
    try:
        with open("food_dataset_metadata.json", "r") as f:
            metadata = json.load(f)
    except FileNotFoundError:
        print("❌ Metadata not found. Run create_food_index() first.")
        return
    
    print("🧠 Creating demo embeddings for food similarity search...")
    
    # Create realistic demo data structure
    demo_data = {
        "embedding_dim": 128,
        "similarity_groups": {
            "rice_dishes": ["biryani", "pulao", "fried_rice"],
            "sweets": ["gulab_jamun", "rasgulla", "laddu", "jalebi"],
            "curries": ["butter_chicken", "dal_makhani", "paneer_makhani"],
            "breads": ["naan", "roti", "paratha", "bhatura"],
            "snacks": ["samosa", "pakora", "chaat", "dosa"]
        },
        "sample_urls": []
    }
    
    # Generate sample image URLs for demo
    for i in range(50):
        demo_data["sample_urls"].append(f"https://picsum.photos/300/300?random={i+100}")
    
    # Save demo data
    with open("demo_embeddings.json", "w") as f:
        json.dump(demo_data, f, indent=2)
    
    print("✅ Demo embeddings created!")
    print("🔍 Ready for similarity search!")

if __name__ == "__main__":
    print("🚀 ImageX Food Dataset Setup")
    print("=" * 40)
    
    # Step 1: Analyze dataset
    metadata = create_food_index()
    
    # Step 2: Create demo embeddings
    create_demo_embeddings()
    
    print("\n🎉 Setup Complete!")
    print("\nNext steps:")
    print("1. Start backend: python3 main.py")
    print("2. Start frontend: cd ../frontend && npm run dev")
    print("3. Visit: http://localhost:3000")
    print("\n🍛 Your Indian food similarity search is ready!")