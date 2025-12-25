#!/usr/bin/env python3
"""
Simple training setup for ImageX food dataset
"""
import os
import json
import random
from pathlib import Path

def prepare_training_data():
    """Prepare food dataset for training"""
    dataset_path = Path("dataset")
    
    if not dataset_path.exists():
        print("❌ Dataset directory not found!")
        return
    
    # Collect all food categories and images
    food_categories = []
    image_count = 0
    
    print("📊 Analyzing Indian Food Dataset...")
    print("=" * 50)
    
    for category_dir in sorted(dataset_path.iterdir()):
        if category_dir.is_dir():
            category_name = category_dir.name
            images = list(category_dir.glob("*.jpg")) + list(category_dir.glob("*.png"))
            
            if images:
                food_categories.append({
                    "name": category_name,
                    "display_name": category_name.replace("_", " ").title(),
                    "image_count": len(images),
                    "sample_images": [str(img) for img in images[:3]]
                })
                image_count += len(images)
    
    # Display dataset statistics
    print(f"🍛 Found {len(food_categories)} food categories")
    print(f"📸 Total images: {image_count}")
    print(f"📈 Average images per category: {image_count // len(food_categories)}")
    
    print("\n🏷️ Food Categories:")
    for i, category in enumerate(food_categories[:15]):
        print(f"  {i+1:2d}. {category['display_name']} ({category['image_count']} images)")
    
    if len(food_categories) > 15:
        print(f"  ... and {len(food_categories) - 15} more categories")
    
    # Save training metadata
    training_metadata = {
        "dataset_type": "indian_food",
        "total_categories": len(food_categories),
        "total_images": image_count,
        "categories": food_categories,
        "training_ready": True
    }
    
    with open("training_metadata.json", "w") as f:
        json.dump(training_metadata, f, indent=2)
    
    print(f"\n✅ Training metadata saved to: training_metadata.json")
    return training_metadata

def create_training_plan():
    """Create a training plan for the food dataset"""
    
    print("\n🎯 ImageX Training Plan")
    print("=" * 50)
    
    print("📋 Training Steps:")
    print("1. Install PyTorch: pip install torch torchvision")
    print("2. Install other deps: pip install efficientnet-pytorch faiss-cpu pillow")
    print("3. Run training: python3 train.py")
    print("4. Build FAISS index: python3 build_index.py")
    print("5. Update server to use trained model")
    
    print("\n⚙️ Training Configuration:")
    print("• Model: Triplet Network + EfficientNet-B0")
    print("• Embedding: 128-dimensional vectors")
    print("• Loss: Triplet Loss (margin=1.0)")
    print("• Epochs: 50 (adjustable)")
    print("• Batch Size: 16")
    
    print("\n🔄 Training Process:")
    print("1. Generate triplets (anchor, positive, negative)")
    print("2. Train model to minimize triplet loss")
    print("3. Generate embeddings for all images")
    print("4. Build FAISS index for fast search")
    
    print("\n📊 Expected Results:")
    print("• Similar food images grouped together")
    print("• Fast similarity search (<100ms)")
    print("• Scalable to 1000+ images")

def install_dependencies():
    """Show how to install training dependencies"""
    
    print("\n📦 Installing Training Dependencies")
    print("=" * 50)
    
    commands = [
        "# Create virtual environment",
        "python3 -m venv training_env",
        "source training_env/bin/activate",
        "",
        "# Install PyTorch (CPU version)",
        "pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu",
        "",
        "# Install other dependencies", 
        "pip install efficientnet-pytorch",
        "pip install faiss-cpu",
        "pip install pillow numpy tqdm",
        "",
        "# Run training",
        "python3 train.py"
    ]
    
    print("Run these commands:")
    for cmd in commands:
        print(f"  {cmd}")

if __name__ == "__main__":
    print("🚀 ImageX Food Dataset Training Setup")
    print("=" * 60)
    
    # Step 1: Analyze dataset
    metadata = prepare_training_data()
    
    if metadata and metadata["training_ready"]:
        # Step 2: Show training plan
        create_training_plan()
        
        # Step 3: Show installation commands
        install_dependencies()
        
        print(f"\n🎉 Ready to train on {metadata['total_images']} food images!")
        print("💡 Tip: Start with a smaller subset for testing")
    else:
        print("❌ Dataset not ready for training")