#!/usr/bin/env python3
"""
Optimized training for Intel i7 laptop
"""

# Laptop-optimized settings
TRAINING_CONFIG = {
    "batch_size": 8,        # Smaller batch for less RAM usage
    "num_epochs": 30,       # Fewer epochs for faster training
    "learning_rate": 0.001,
    "num_triplets": 1000,   # Reduced triplets for speed
    "image_size": 224,
    "embedding_dim": 128,
    "num_workers": 2        # CPU cores for data loading
}

def estimate_training_time():
    """Estimate training time on Intel i7"""
    
    total_images = 4000
    batch_size = TRAINING_CONFIG["batch_size"]
    epochs = TRAINING_CONFIG["num_epochs"]
    
    batches_per_epoch = total_images // batch_size
    total_batches = batches_per_epoch * epochs
    
    # Estimate ~2 seconds per batch on i7
    seconds_per_batch = 2
    total_seconds = total_batches * seconds_per_batch
    
    hours = total_seconds // 3600
    minutes = (total_seconds % 3600) // 60
    
    print(f"📊 Training Estimate for Intel i7:")
    print(f"   • Total batches: {total_batches}")
    print(f"   • Estimated time: {hours}h {minutes}m")
    print(f"   • Memory usage: ~4-6GB RAM")
    print(f"   • CPU usage: High (all cores)")

if __name__ == "__main__":
    estimate_training_time()