# ImageX - AI-Powered Image Similarity Search

An advanced AI system that finds visually similar images using deep metric learning with Triplet Networks.

## Architecture
- **Frontend**: Next.js + Tailwind CSS + shadcn/ui (Vercel)
- **Backend**: FastAPI + PyTorch + FAISS (Hugging Face Spaces)
- **ML Model**: Triplet Network with EfficientNet backbone

## Quick Start

### Frontend
```bash
cd frontend
npm install
npm run dev
```

### Backend
```bash
cd backend
pip install -r requirements.txt
python main.py
```

## Features
- Drag & drop image upload
- Real-time similarity search
- Responsive grid results
- Dark mode UI
- FAISS-powered fast search