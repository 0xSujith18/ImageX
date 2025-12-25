import torch
from torchvision import transforms
from PIL import Image
import numpy as np

class ImagePreprocessor:
    def __init__(self, image_size=224):
        self.transform = transforms.Compose([
            transforms.Resize((image_size, image_size)),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], 
                               std=[0.229, 0.224, 0.225])
        ])
    
    def preprocess(self, image_path_or_pil):
        """Preprocess image for model inference"""
        if isinstance(image_path_or_pil, str):
            image = Image.open(image_path_or_pil).convert('RGB')
        else:
            image = image_path_or_pil.convert('RGB')
        
        tensor = self.transform(image).unsqueeze(0)
        return tensor
    
    def preprocess_batch(self, image_paths):
        """Preprocess batch of images"""
        tensors = []
        for path in image_paths:
            tensor = self.preprocess(path)
            tensors.append(tensor.squeeze(0))
        
        return torch.stack(tensors)

def create_triplet_dataset(image_paths, labels, num_triplets=1000):
    """Generate triplets for training"""
    triplets = []
    
    # Group images by class
    class_to_images = {}
    for img_path, label in zip(image_paths, labels):
        if label not in class_to_images:
            class_to_images[label] = []
        class_to_images[label].append(img_path)
    
    classes = list(class_to_images.keys())
    
    for _ in range(num_triplets):
        # Select anchor class
        anchor_class = np.random.choice(classes)
        anchor_images = class_to_images[anchor_class]
        
        # Select anchor and positive from same class
        anchor_img = np.random.choice(anchor_images)
        positive_img = np.random.choice(anchor_images)
        
        # Select negative from different class
        negative_class = np.random.choice([c for c in classes if c != anchor_class])
        negative_img = np.random.choice(class_to_images[negative_class])
        
        triplets.append((anchor_img, positive_img, negative_img))
    
    return triplets