"""
Main application entry point.
"""
from app.src import create_app
from transformers import pipeline

app = create_app()

# @app.routes("/summary")
# def summary(){
#     pipe = pipeline("summarization")

#     results = pipe("ss")
#     return jsonify(results)
# }

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

