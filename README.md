# Text Summarization and Sentiment Analysis API

A simple and optimized Flask API for text summarization and sentiment analysis using Transformers pipelines.

## Models Used

- **Sentiment Analysis**: `distilbert/distilbert-base-uncased-finetuned-sst-2-english`
- **Summarization**: `facebook/bart-large-cnn`

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the API

```bash
python app.py
```

The API will start on `http://localhost:5000`

## API Endpoints

### 1. Health Check
- **GET** `/health`
- Returns API status

### 2. Sentiment Analysis
- **POST** `/sentiment`
- **Request Body**:
```json
{
  "text": "I love this product! It's amazing."
}
```
- **Response**:
```json
{
  "text": "I love this product! It's amazing.",
  "sentiment": "POSITIVE",
  "confidence": 0.9998
}
```

### 3. Text Summarization
- **POST** `/summarize`
- **Request Body**:
```json
{
  "text": "Your long text here...",
  "max_length": 130,
  "min_length": 30
}
```
- **Response**:
```json
{
  "original_text": "Your long text here...",
  "summary": "Summarized text...",
  "original_length": 500,
  "summary_length": 120
}
```

### 4. Combined Analysis
- **POST** `/analyze`
- Performs both sentiment analysis and summarization
- **Request Body**:
```json
{
  "text": "Your text here...",
  "max_length": 130,
  "min_length": 30
}
```

## Example Usage

### Using curl:

```bash
# Sentiment Analysis
curl -X POST http://localhost:5000/sentiment \
  -H "Content-Type: application/json" \
  -d '{"text": "This is a great day!"}'

# Summarization
curl -X POST http://localhost:5000/summarize \
  -H "Content-Type: application/json" \
  -d '{"text": "Your long article text here...", "max_length": 130, "min_length": 30}'

# Combined Analysis
curl -X POST http://localhost:5000/analyze \
  -H "Content-Type: application/json" \
  -d '{"text": "Your text here..."}'
```

### Using Python:

```python
import requests

# Sentiment Analysis
response = requests.post('http://localhost:5000/sentiment', 
                        json={'text': 'I love this!'})
print(response.json())

# Summarization
response = requests.post('http://localhost:5000/summarize',
                        json={'text': 'Your long text...', 
                              'max_length': 130, 
                              'min_length': 30})
print(response.json())
```

## Notes

- Models are loaded once at startup for optimal performance
- The API uses CPU by default. To use GPU, change `device=-1` to `device=0` in `app.py` (requires CUDA)
- First run will download the models (may take a few minutes)

