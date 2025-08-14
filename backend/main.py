from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
# Enable CORS to allow requests from the Minetest mod
CORS(app)

@app.route('/generate', methods=['POST'])
def generate():
    """
    API endpoint to generate a story snippet based on a prompt.
    This is a mock endpoint that returns a hardcoded response.
    """
    data = request.get_json()
    if not data or 'prompt' not in data:
        return jsonify({"error": "Prompt is required"}), 400

    prompt = data.get('prompt', '')

    # Mock AI logic based on the prompt
    if "forest" in prompt.lower():
        story_text = "The trees in this ancient forest seem to whisper secrets to each other. Sunlight struggles to pierce the canopy, and strange flora glows with a soft, ethereal light."
    elif "cave" in prompt.lower():
        story_text = "You discover a dark cave entrance. A cool, damp breeze carrying the scent of earth and something metallic flows out."
    else:
        story_text = "The world shifts around your words. You sense a new energy in the air, but the result is not yet clear."

    response = {
        "story_text": story_text
    }
    return jsonify(response)

if __name__ == '__main__':
    # Running on 0.0.0.0 makes it accessible from the Minetest client
    app.run(host='0.0.0.0', port=5001, debug=True)
