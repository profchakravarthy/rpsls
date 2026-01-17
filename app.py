import os
import io
import base64
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from google import genai
from google.genai import types
from PIL import Image
import game_logic

load_dotenv()

app = Flask(__name__)

# Initialize Gemini Client
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    try:
        data = request.json
        image_data = data.get('image')
        
        if not image_data:
            return jsonify({"error": "No image provided"}), 400

        # Decode base64 image
        header, encoded = image_data.split(",", 1)
        image_bytes = base64.b64decode(encoded)
        image = Image.open(io.BytesIO(image_bytes))

        # Prompt for Gemini
        prompt = """
        Analyze this image and identify the hand gesture for the game Rock, Paper, Scissors, Lizard, Spock.
        
        The gestures are:
        - Rock: Fist
        - Paper: Open palm, flat hand
        - Scissors: Two fingers (index and middle) extended
        - Lizard: Hand like a sock puppet mouth close (fingers together, thumb below)
        - Spock: Vulcan salute (fingers split between middle and ring finger)
        
        Return ONLY the name of the gesture identified from this list: [Rock, Paper, Scissors, Lizard, Spock].
        If user hand is not clearly visible or it is none of these, return "Unknown".
        """

        response = client.models.generate_content(
            model="gemini-2.0-flash-exp",
            contents=[prompt, image]
        )
        
        user_move = response.text.strip()
        
        # Simple cleaning if the model returns extra text (though prompt says ONLY)
        for move in game_logic.MOVES:
            if move.lower() in user_move.lower():
                user_move = move
                break
        
        if user_move not in game_logic.MOVES:
             return jsonify({
                "user_move": "Unknown",
                "computer_move": "-",
                "winner": "None",
                "message": "Could not recognize the move. Please try again."
            })

        computer_move = game_logic.get_computer_move()
        winner, message = game_logic.determine_winner(user_move, computer_move)

        return jsonify({
            "user_move": user_move,
            "computer_move": computer_move,
            "winner": winner,
            "message": message
        })

    except Exception as e:
        print(f"Error: {e}")
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
