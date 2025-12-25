import torch
import torch.optim as optim
from torch.utils.data import Dataset, DataLoader
import os
import glob
from PIL import Image
import numpy as np
from tqdm import tqdm

from model import TripletNetwork, TripletLoss
from utils import ImagePreprocessor, create_triplet_dataset
from search_engine import SimilaritySearchEngine

class TripletDataset(Dataset):
    def __init__(self, triplets, preprocessor):
        self.triplets = triplets
        self.preprocessor = preprocessor
    
    def __len__(self):
        return len(self.triplets)
    
    def __getitem__(self, idx):
        anchor_path, positive_path, negative_path = self.triplets[idx]
        
        anchor = self.preprocessor.preprocess(anchor_path).squeeze(0)
        positive = self.preprocessor.preprocess(positive_path).squeeze(0)
        negative = self.preprocessor.preprocess(negative_path).squeeze(0)
        
        return anchor, positive, negative

def collect_dataset(dataset_path):
    """Collect images from dataset directory organized by class"""
    image_paths = []
    labels = []
    
    class_dirs = [d for d in os.listdir(dataset_path) 
                  if os.path.isdir(os.path.join(dataset_path, d))]
    
    for class_idx, class_name in enumerate(class_dirs):
        class_path = os.path.join(dataset_path, class_name)
        class_images = glob.glob(os.path.join(class_path, "*.jpg")) + \
                     glob.glob(os.path.join(class_path, "*.png"))
        
        image_paths.extend(class_images)
        labels.extend([class_idx] * len(class_images))
    
    return image_paths, labels

def train_model(dataset_path, num_epochs=50, batch_size=16, learning_rate=0.001):
    """Train the Triplet Network"""
    
    # Collect dataset
    print("Collecting dataset...")
    image_paths, labels = collect_dataset(dataset_path)
    print(f"Found {len(image_paths)} images in {len(set(labels))} classes")
    
    # Create triplets
    print("Creating triplets...")
    triplets = create_triplet_dataset(image_paths, labels, num_triplets=2000)
    
    # Initialize components
    preprocessor = ImagePreprocessor()
    model = TripletNetwork(embedding_dim=128)
    criterion = TripletLoss(margin=1.0)
    optimizer = optim.Adam(model.parameters(), lr=learning_rate)
    
    # Create dataset and dataloader
    dataset = TripletDataset(triplets, preprocessor)
    dataloader = DataLoader(dataset, batch_size=batch_size, shuffle=True)
    
    # Training loop
    model.train()
    for epoch in range(num_epochs):
        total_loss = 0
        
        progress_bar = tqdm(dataloader, desc=f"Epoch {epoch+1}/{num_epochs}")
        for batch_idx, (anchor, positive, negative) in enumerate(progress_bar):
            optimizer.zero_grad()
            
            # Forward pass
            anchor_emb = model(anchor)
            positive_emb = model(positive)
            negative_emb = model(negative)
            
            # Compute loss
            loss = criterion(anchor_emb, positive_emb, negative_emb)
            
            # Backward pass
            loss.backward()
            optimizer.step()
            
            total_loss += loss.item()
            progress_bar.set_postfix({'Loss': f'{loss.item():.4f}'})
        
        avg_loss = total_loss / len(dataloader)
        print(f"Epoch {epoch+1}/{num_epochs}, Average Loss: {avg_loss:.4f}")
        
        # Save checkpoint every 10 epochs
        if (epoch + 1) % 10 == 0:
            torch.save(model.state_dict(), f"triplet_model_epoch_{epoch+1}.pth")
    
    # Save final model
    torch.save(model.state_dict(), "triplet_model.pth")
    print("Training completed! Model saved as 'triplet_model.pth'")
    
    return model

def build_search_index(model, dataset_path, output_dir="./"):
    """Build FAISS search index from trained model"""
    
    print("Building search index...")
    
    # Collect all images
    image_paths, _ = collect_dataset(dataset_path)
    
    # Generate embeddings
    preprocessor = ImagePreprocessor()
    model.eval()
    
    embeddings = []
    valid_paths = []
    
    with torch.no_grad():
        for img_path in tqdm(image_paths, desc="Generating embeddings"):
            try:
                img_tensor = preprocessor.preprocess(img_path)
                embedding = model(img_tensor).numpy().flatten()
                embeddings.append(embedding)
                valid_paths.append(img_path)
            except Exception as e:
                print(f"Error processing {img_path}: {e}")
                continue
    
    # Build FAISS index
    embeddings_array = np.array(embeddings)
    search_engine = SimilaritySearchEngine(embedding_dim=128)
    search_engine.build_index(embeddings_array, valid_paths)
    
    # Save index
    index_path = os.path.join(output_dir, "faiss_index.bin")
    metadata_path = os.path.join(output_dir, "index_metadata.pkl")
    search_engine.save_index(index_path, metadata_path)
    
    print(f"Search index built and saved!")
    return search_engine

if __name__ == "__main__":
    # Example usage
    dataset_path = "dataset"  # Should contain class folders with images
    
    if not os.path.exists(dataset_path):
        print(f"Dataset path '{dataset_path}' not found!")
        print("Please create a dataset directory with class-wise folders containing images.")
        print("Example structure:")
        print("dataset/")
        print("  ├── class1/")
        print("  │   ├── image1.jpg")
        print("  │   └── image2.jpg")
        print("  └── class2/")
        print("      ├── image3.jpg")
        print("      └── image4.jpg")
    else:
        # Train model
        model = train_model(dataset_path)
        
        # Build search index
        build_search_index(model, dataset_path)