# BIS Standards Recommendation System - Setup Instructions

## Prerequisites
- Python 3.8+
- Node.js 14+
- OpenAI API Key

## Step-by-Step Setup

### 1. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Edit .env and add your OpenAI API key
# OPENAI_API_KEY=sk-your-key-here

# Run migrations
python manage.py migrate

# Start Django server
python manage.py runserver
```

Backend will run on: http://localhost:8000

### 2. Frontend Setup

Open a new terminal:

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start React app
npm start
```

Frontend will run on: http://localhost:3000

## Testing the System

### Sample Test Queries:
1. "steel reinforcement bars for construction"
2. "ordinary portland cement 53 grade"
3. "coarse aggregates for concrete"
4. "TMT bars for building"
5. "ready mix concrete M30 grade"

### Expected Response Format:
```json
{
  "product": "steel reinforcement bars",
  "category": "steel",
  "standards": [
    {
      "code": "IS 1786",
      "title": "High Strength Deformed Steel Bars",
      "reason": "Used in reinforced concrete structures",
      "confidence": 0.92
    }
  ],
  "latency": 1.23
}
```

## API Testing with curl

```bash
curl -X POST http://localhost:8000/api/recommend/ \
  -H "Content-Type: application/json" \
  -d '{"query": "steel bars for construction"}'
```

## Troubleshooting

### Backend Issues:
- **Module not found**: Make sure virtual environment is activated
- **OpenAI error**: Check your API key in .env file
- **Port 8000 in use**: Change port with `python manage.py runserver 8001`

### Frontend Issues:
- **Port 3000 in use**: React will prompt to use another port
- **CORS errors**: Make sure backend is running on port 8000
- **Connection refused**: Check backend is running

## Project Structure

```
bis-system/
├── backend/
│   ├── bis_project/          # Django project settings
│   ├── api/                  # REST API app
│   │   ├── views.py         # API endpoints
│   │   ├── rag_pipeline.py  # RAG logic
│   │   └── urls.py          # API routes
│   ├── data/                # FAISS index & chunks (auto-created)
│   ├── requirements.txt     # Python dependencies
│   └── manage.py           # Django CLI
├── frontend/
│   ├── src/
│   │   ├── App.js          # Main React component
│   │   ├── App.css         # Styles
│   │   └── index.js        # Entry point
│   ├── public/
│   └── package.json        # Node dependencies
└── README.md
```

## How It Works

1. **User Input**: Enter product description in React frontend
2. **API Call**: Frontend sends POST request to Django backend
3. **RAG Pipeline**:
   - Query is embedded using sentence-transformers
   - FAISS retrieves top 8 similar BIS standards
   - Context is sent to OpenAI GPT-3.5
   - LLM generates structured recommendations
4. **Response**: Frontend displays standards with confidence scores

## Data

The system includes 12 sample BIS standards covering:
- Cement (IS 269, IS 8112, IS 12269)
- Steel (IS 1786, IS 2062)
- Concrete (IS 456, IS 10262, IS 1343)
- Aggregates (IS 383)
- Testing (IS 4031, IS 1199)
- Design (IS 875)

To add more standards, edit `backend/api/rag_pipeline.py` in the `create_sample_index()` method.

## Performance

- Average latency: 1-3 seconds
- Embedding model: all-MiniLM-L6-v2 (fast, lightweight)
- LLM: GPT-3.5-turbo (cost-effective)
- Vector search: FAISS (efficient)

## Next Steps

To improve the system:
1. Add more BIS standards to the dataset
2. Implement query caching
3. Add category filters
4. Track analytics (popular queries)
5. Add PDF upload for custom standards
