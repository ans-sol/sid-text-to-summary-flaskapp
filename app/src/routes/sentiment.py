"""
Sentiment analysis routes blueprint.
"""
from flask import Blueprint, request, jsonify
from app.src.models import get_sentiment_analyzer
import logging

logger = logging.getLogger(__name__)
bp = Blueprint('sentiment', __name__)


@bp.route('/sentiment', methods=['POST'])
def analyze_sentiment():
    """
    Analyze sentiment of input text
    Expected JSON: {"text": "your text here"}
    """
    try:
        data = request.get_json()
        
        if not data or 'text' not in data:
            return jsonify({
                "error": "Missing 'text' field in request body"
            }), 400
        
        text = data['text']
        
        if not isinstance(text, str) or not text.strip():
            return jsonify({
                "error": "Text must be a non-empty string"
            }), 400
        
        # Get sentiment analyzer (initialized once)
        sentiment_analyzer = get_sentiment_analyzer()
        
        # Perform sentiment analysis
        result = sentiment_analyzer(text)[0]
        
        return jsonify({
            "text": text,
            "sentiment": result['label'],
            "confidence": round(result['score'], 4)
        }), 200
        
    except Exception as e:
        logger.error(f"Error in sentiment analysis: {str(e)}")
        return jsonify({
            "error": "Internal server error",
            "message": str(e)
        }), 500

