# BIS Standards Recommendation System

AI-powered system to recommend BIS standards for building materials using RAG.

## Tech Stack
- Frontend: React (JSX)
- Backend: Django REST Framework
- Vector DB: FAISS
- Embeddings: HuggingFace (all-MiniLM-L6-v2)
- LLM: OpenAI API

## Quick Start

### Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

### Frontend Setup
```bash
cd frontend
npm install
npm start
```

### Environment Variables
Create `backend/.env`:
```
OPENAI_API_KEY=your_key_here
```

## Sample Test Queries
1. "steel reinforcement bars for construction"
2. "ordinary portland cement 53 grade"
3. "coarse aggregates for concrete"
4. "TMT bars for building"
5. "ready mix concrete M30 grade"

## API Endpoint
POST http://localhost:8000/api/recommend/
Body: {"query": "your product description"}

## Project Structure
```
bis-system/
├── backend/          # Django REST API
├── frontend/         # React app
└── README.md
```
