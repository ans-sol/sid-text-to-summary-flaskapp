from flask import Blueprint, request, jsonify
from transformers import pipeline
from app.src.models import get_summarizer

test_bp = Blueprint("test",__name__)

@test_bp.route("/test-summarize",methods=["POST"])
def get_summarize():
    data = request.get_json()

    pipe = get_summarizer()
    response = pipe(data['text'])
    return jsonify(response)
