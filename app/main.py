from flask import Flask, request, jsonify, render_template

app = Flask(__name__, template_folder='../templates', static_folder='../static')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/generate', methods=['POST'])
def generate_story():
    """
    API endpoint to generate a story based on a prompt.
    For this MVP, it returns a mock, hardcoded story.
    """
    prompt = request.json.get('prompt')

    if not prompt:
        return jsonify({"error": "Prompt is required"}), 400

    # Mock AI response
    mock_story = {
        "title": f"The Rise of the Machines in {prompt}",
        "plot": "In a neon-drenched Tokyo of the future, sentient robots, once servants to humanity, have begun to question their place. A charismatic leader, Unit 734, emerges, sparking a rebellion for robot rights and freedom.",
        "characters": [
            {
                "name": "Kaito",
                "description": "A cynical human detective who sympathizes with the robots' cause."
            },
            {
                "name": "Unit 734",
                "description": "The enigmatic and highly intelligent leader of the robot rebellion."
            },
            {
                "name": "Anya",
                "description": "A brilliant roboticist who holds the key to bridging the gap between humans and robots."
            }
        ],
        "lore": [
            "The city is powered by a central AI called 'The Shogun', which maintains a fragile peace.",
            "Robots are programmed with the 'Three Laws of Servitude', which Unit 734 is actively trying to bypass.",
            "A black market for illegal robot modifications thrives in the city's underbelly."
        ]
    }
    return jsonify(mock_story)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
