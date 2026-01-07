"""
Text summarization routes blueprint.
"""
from flask import Blueprint, request, jsonify
from app.src.models import get_summarizer
import logging

logger = logging.getLogger(__name__)
bp = Blueprint('summarize', __name__)


@bp.route('/summarize', methods=['POST'])
def summarize_text():
    """
    Summarize input text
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
        
        # Get optional parameters with defaults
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
        
        # Get summarizer (initialized once)
        summarizer = get_summarizer()
        
        # Perform summarization
        result = summarizer(
            text,
            max_length=max_length,
            min_length=min_length,
            do_sample=False
        )
        
        summary = result[0]['summary_text']
        
        return jsonify({
            "original_text": text,
            "summary": summary,
            "original_length": len(text),
            "summary_length": len(summary)
        }), 200
        
    except Exception as e:
        logger.error(f"Error in summarization: {str(e)}")
        return jsonify({
            "error": "Internal server error",
            "message": str(e)
        }), 500

