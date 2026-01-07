"""
Pipeline models initialization module.
Ensures pipelines are initialized only once.
"""
from transformers import pipeline
import logging

logger = logging.getLogger(__name__)

# Global variables to store pipeline instances
_sentiment_analyzer = None
_summarizer = None


def get_sentiment_analyzer():
    """Get or initialize sentiment analysis pipeline"""
    global _sentiment_analyzer
    if _sentiment_analyzer is None:
        logger.info("Loading sentiment analysis model...")
        _sentiment_analyzer = pipeline(
            "sentiment-analysis",
            model="distilbert/distilbert-base-uncased-finetuned-sst-2-english",
        )
        logger.info("Sentiment analysis model loaded successfully!")
    return _sentiment_analyzer


def get_summarizer():
    """Get or initialize summarization pipeline"""
    global _summarizer
    if _summarizer is None:
        logger.info("Loading summarization model...")
        _summarizer = pipeline(
            "summarization",
            model="facebook/bart-large-cnn",
            device=-1  # Use CPU (-1) or GPU (0) if available
        )
        logger.info("Summarization model loaded successfully!")
    return _summarizer


def initialize_models():
    """Initialize all models at startup"""
    logger.info("Initializing all models...")
    get_sentiment_analyzer()
    get_summarizer()
    logger.info("All models initialized successfully!")

