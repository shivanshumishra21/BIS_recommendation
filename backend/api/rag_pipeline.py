import os
import json
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer
from openai import OpenAI
from django.conf import settings


class RAGPipeline:
    def __init__(self):
        print("Initializing RAG Pipeline...")
        
        # Load embedding model
        self.embedder = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')
        
        # Initialize OpenAI
        self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
        
        # Load or create FAISS index
        self.index_path = os.path.join(settings.BASE_DIR, 'data', 'faiss_index.bin')
        self.chunks_path = os.path.join(settings.BASE_DIR, 'data', 'chunks.json')
        
        if os.path.exists(self.index_path) and os.path.exists(self.chunks_path):
            self.load_index()
        else:
            self.create_sample_index()
        
        print("RAG Pipeline ready!")
    
    def create_sample_index(self):
        """Create sample BIS standards data"""
        print("Creating sample BIS data...")
        
        # Sample BIS standards data
        self.chunks = [
            {
                "code": "IS 1786",
                "title": "High Strength Deformed Steel Bars and Wires for Concrete Reinforcement",
                "content": "This standard covers high strength deformed steel bars and wires for concrete reinforcement. Used in reinforced concrete structures, buildings, bridges. Grades: Fe 415, Fe 500, Fe 550, Fe 600. TMT bars, reinforcement bars, rebars."
            },
            {
                "code": "IS 269",
                "title": "Ordinary Portland Cement - 33 Grade",
                "content": "This standard covers 33 grade ordinary portland cement. Used for general construction work, plastering, masonry. Lower strength applications. OPC 33 grade cement."
            },
            {
                "code": "IS 12269",
                "title": "Ordinary Portland Cement - 53 Grade",
                "content": "This standard covers 53 grade ordinary portland cement. High early strength, used for high-rise buildings, bridges, concrete roads. OPC 53 grade cement, high strength cement."
            },
            {
                "code": "IS 8112",
                "title": "Ordinary Portland Cement - 43 Grade",
                "content": "This standard covers 43 grade ordinary portland cement. Used for plain and reinforced concrete structures, precast items. OPC 43 grade cement, general purpose cement."
            },
            {
                "code": "IS 456",
                "title": "Plain and Reinforced Concrete - Code of Practice",
                "content": "Code of practice for plain and reinforced concrete structures. Covers design, construction, materials. Concrete mix design, structural concrete, RCC design."
            },
            {
                "code": "IS 383",
                "title": "Coarse and Fine Aggregates for Concrete",
                "content": "Specification for coarse and fine aggregates from natural sources for concrete. Covers grading, quality requirements. Sand, gravel, crushed stone, aggregates for concrete mix."
            },
            {
                "code": "IS 2062",
                "title": "Hot Rolled Medium and High Tensile Structural Steel",
                "content": "Covers hot rolled medium and high tensile structural steel. Used for structural applications, steel frames, trusses. Grades: E250, E350, E410, E450. Structural steel sections."
            },
            {
                "code": "IS 4031",
                "title": "Methods of Physical Tests for Hydraulic Cement",
                "content": "Methods for physical testing of hydraulic cement. Fineness, setting time, soundness, compressive strength tests. Cement testing, quality control."
            },
            {
                "code": "IS 10262",
                "title": "Concrete Mix Proportioning - Guidelines",
                "content": "Guidelines for concrete mix proportioning. Covers mix design for different grades M10 to M60. Ready mix concrete, concrete mix design, proportioning."
            },
            {
                "code": "IS 1343",
                "title": "Prestressed Concrete - Code of Practice",
                "content": "Code of practice for prestressed concrete. Covers design and construction of prestressed concrete structures. Pre-tensioned, post-tensioned concrete."
            },
            {
                "code": "IS 875",
                "title": "Code of Practice for Design Loads for Buildings and Structures",
                "content": "Code for design loads including dead loads, live loads, wind loads, seismic loads. Structural design, load calculations."
            },
            {
                "code": "IS 1199",
                "title": "Fresh Concrete - Methods of Sampling, Testing and Analysis",
                "content": "Methods for sampling and testing fresh concrete. Slump test, compaction factor, workability tests. Fresh concrete testing, quality control."
            },
        ]
        
        # Generate embeddings
        texts = [f"{c['code']} {c['title']} {c['content']}" for c in self.chunks]
        embeddings = self.embedder.encode(texts, show_progress_bar=False)
        
        # Create FAISS index
        dimension = embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dimension)
        self.index.add(embeddings.astype('float32'))
        
        # Save index and chunks
        os.makedirs(os.path.dirname(self.index_path), exist_ok=True)
        faiss.write_index(self.index, self.index_path)
        
        with open(self.chunks_path, 'w') as f:
            json.dump(self.chunks, f, indent=2)
        
        print(f"Created index with {len(self.chunks)} standards")
    
    def load_index(self):
        """Load existing FAISS index"""
        print("Loading existing index...")
        self.index = faiss.read_index(self.index_path)
        
        with open(self.chunks_path, 'r') as f:
            self.chunks = json.load(f)
        
        print(f"Loaded index with {len(self.chunks)} standards")
    
    def retrieve(self, query, top_k=8):
        """Retrieve relevant chunks"""
        query_embedding = self.embedder.encode([query], show_progress_bar=False)
        distances, indices = self.index.search(query_embedding.astype('float32'), top_k)
        
        results = []
        for idx, dist in zip(indices[0], distances[0]):
            if idx < len(self.chunks):
                chunk = self.chunks[idx].copy()
                chunk['distance'] = float(dist)
                results.append(chunk)
        
        return results
    
    def generate_response(self, query, context_chunks):
        """Generate response using LLM"""
        
        # Format context
        context = "\n\n".join([
            f"Standard: {c['code']}\nTitle: {c['title']}\nDetails: {c['content']}"
            for c in context_chunks
        ])
        
        # Master prompt
        prompt = f"""You are a BIS expert for building materials.

Input:
Product: {query}

Context:
{context}

Task:
- Extract product attributes (material, use, type)
- Identify relevant BIS standards from context
- Rank by relevance
- Select top 3-5

Rules:
- Use ONLY context provided above
- No hallucination - if standard not in context, don't mention it
- Prefer specific standards over general ones
- If insufficient data, return error

Output JSON (strict format):
{{
  "product": "<normalized product name>",
  "category": "<cement|steel|concrete|aggregate|unknown>",
  "standards": [
    {{
      "code": "IS XXXX",
      "title": "Standard Title",
      "reason": "Why this standard is relevant",
      "confidence": 0.95
    }}
  ]
}}

If insufficient data, return:
{{"error": "Insufficient data to recommend standards"}}

Respond with ONLY valid JSON, no other text."""

        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a BIS standards expert. Always respond with valid JSON only."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.1,
                max_tokens=800
            )
            
            result_text = response.choices[0].message.content.strip()
            
            # Parse JSON
            result = json.loads(result_text)
            return result
            
        except json.JSONDecodeError as e:
            return {
                "error": "Failed to parse LLM response",
                "raw_response": result_text if 'result_text' in locals() else "No response"
            }
        except Exception as e:
            return {"error": f"LLM error: {str(e)}"}
    
    def recommend(self, query):
        """Main recommendation pipeline"""
        
        # Retrieve relevant chunks
        context_chunks = self.retrieve(query, top_k=8)
        
        if not context_chunks:
            return {"error": "No relevant standards found"}
        
        # Generate response
        result = self.generate_response(query, context_chunks)
        
        return result
