"""
Combined analysis routes blueprint (sentiment + summarization).
"""
from flask import Blueprint, request, jsonify
from app.src.models import get_sentiment_analyzer, get_summarizer
import logging

logger = logging.getLogger(__name__)
bp = Blueprint('analyze', __name__)


@bp.route('/analyze', methods=['POST'])
def analyze_both():
    """
    Perform both sentiment analysis and summarization
    Expected JSON: {"text": "your text here", "max_length": 130, "min_length": 30}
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
        
        # Get optional parameters
        max_length = data.get('max_length', 130)
        min_length = data.get('min_length', 30)
        
        # Validate parameters
        if not isinstance(max_length, int) or max_length < 1:
            return jsonify({
                "error": "max_length must be a positive integer"
            }), 400
        
        if not isinstance(min_length, int) or min_length < 1:
            return jsonify({
                "error": "min_length must be a positive integer"
            }), 400
        
        if min_length >= max_length:
            return jsonify({
                "error": "min_length must be less than max_length"
            }), 400
        
        # Get models (initialized once)
        sentiment_analyzer = get_sentiment_analyzer()
        summarizer = get_summarizer()
        
        # Perform both analyses
        sentiment_result = sentiment_analyzer(text)[0]
        summary_result = summarizer(
            text,
            max_length=max_length,
            min_length=min_length,
            do_sample=False
        )
        
        return jsonify({
            "text": text,
            "sentiment": {
                "label": sentiment_result['label'],
                "confidence": round(sentiment_result['score'], 4)
            },
            "summary": summary_result[0]['summary_text'],
            "original_length": len(text),
            "summary_length": len(summary_result[0]['summary_text'])
        }), 200
        
    except Exception as e:
        logger.error(f"Error in combined analysis: {str(e)}")
        return jsonify({
            "error": "Internal server error",
            "message": str(e)
        }), 500

