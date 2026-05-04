# Test Queries for BIS Standards Recommendation System

## Category: Cement

### Query 1: OPC 53 Grade
**Input**: "ordinary portland cement 53 grade"

**Expected Standards**:
- IS 12269 (OPC 53 Grade)
- IS 4031 (Cement Testing)

**Expected Category**: cement

---

### Query 2: General Cement
**Input**: "cement for construction work"

**Expected Standards**:
- IS 8112 (OPC 43 Grade)
- IS 269 (OPC 33 Grade)
- IS 12269 (OPC 53 Grade)

**Expected Category**: cement

---

## Category: Steel

### Query 3: Reinforcement Bars
**Input**: "steel reinforcement bars for construction"

**Expected Standards**:
- IS 1786 (High Strength Deformed Steel Bars)
- IS 456 (Reinforced Concrete Code)

**Expected Category**: steel

---

### Query 4: TMT Bars
**Input**: "TMT bars for building"

**Expected Standards**:
- IS 1786 (High Strength Deformed Steel Bars)

**Expected Category**: steel

---

### Query 5: Structural Steel
**Input**: "structural steel for frames"

**Expected Standards**:
- IS 2062 (Structural Steel)

**Expected Category**: steel

---

## Category: Concrete

### Query 6: Ready Mix Concrete
**Input**: "ready mix concrete M30 grade"

**Expected Standards**:
- IS 10262 (Concrete Mix Proportioning)
- IS 456 (Plain and Reinforced Concrete)

**Expected Category**: concrete

---

### Query 7: Prestressed Concrete
**Input**: "prestressed concrete for bridge"

**Expected Standards**:
- IS 1343 (Prestressed Concrete)
- IS 456 (Reinforced Concrete)

**Expected Category**: concrete

---

### Query 8: Fresh Concrete Testing
**Input**: "testing fresh concrete slump"

**Expected Standards**:
- IS 1199 (Fresh Concrete Testing)
- IS 456 (Concrete Code)

**Expected Category**: concrete

---

## Category: Aggregates

### Query 9: Coarse Aggregates
**Input**: "coarse aggregates for concrete"

**Expected Standards**:
- IS 383 (Coarse and Fine Aggregates)
- IS 10262 (Concrete Mix Design)

**Expected Category**: aggregate

---

### Query 10: Sand for Construction
**Input**: "fine sand for concrete mix"

**Expected Standards**:
- IS 383 (Coarse and Fine Aggregates)

**Expected Category**: aggregate

---

## Mixed/Complex Queries

### Query 11: RCC Structure
**Input**: "materials for RCC building construction"

**Expected Standards**:
- IS 456 (Reinforced Concrete)
- IS 1786 (Steel Bars)
- IS 383 (Aggregates)

**Expected Category**: concrete

---

### Query 12: High Rise Building
**Input**: "cement for high rise building"

**Expected Standards**:
- IS 12269 (OPC 53 Grade)
- IS 456 (Concrete Code)

**Expected Category**: cement

---

## Edge Cases

### Query 13: Vague Query
**Input**: "building materials"

**Expected**: Should return diverse standards or error for insufficient specificity

---

### Query 14: Non-existent Material
**Input**: "bamboo reinforcement standards"

**Expected**: Error message "Insufficient data to recommend standards"

---

### Query 15: Design Loads
**Input**: "design loads for building structure"

**Expected Standards**:
- IS 875 (Design Loads)
- IS 456 (Concrete Code)

**Expected Category**: unknown or concrete

---

## Testing Checklist

- [ ] All cement queries return cement category
- [ ] All steel queries return steel category
- [ ] All concrete queries return concrete category
- [ ] Confidence scores are between 0.0 and 1.0
- [ ] Top standards have confidence > 0.7
- [ ] Response time < 3 seconds
- [ ] No hallucinated standards (only from dataset)
- [ ] Error handling for empty/invalid queries
- [ ] JSON response is properly formatted
- [ ] Latency is included in response

## API Testing Commands

```bash
# Test Query 1
curl -X POST http://localhost:8000/api/recommend/ \
  -H "Content-Type: application/json" \
  -d '{"query": "ordinary portland cement 53 grade"}'

# Test Query 3
curl -X POST http://localhost:8000/api/recommend/ \
  -H "Content-Type: application/json" \
  -d '{"query": "steel reinforcement bars for construction"}'

# Test Query 6
curl -X POST http://localhost:8000/api/recommend/ \
  -H "Content-Type: application/json" \
  -d '{"query": "ready mix concrete M30 grade"}'

# Test Edge Case
curl -X POST http://localhost:8000/api/recommend/ \
  -H "Content-Type: application/json" \
  -d '{"query": "bamboo reinforcement"}'
```

## Expected Performance Metrics

- **Hit Rate @3**: > 80% (relevant standard in top 3)
- **MRR @5**: > 0.7 (mean reciprocal rank)
- **Average Latency**: 1-3 seconds
- **Accuracy**: 100% (no hallucinations)
