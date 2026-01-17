from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

# Mock Data: Students looking for partners
mock_peers = [
    {"name": "Raj M.", "skill": "Dart/Flutter", "level": "Expert", "needs": "Python Backend"},
    {"name": "Rahul K.", "skill": "React JS", "level": "Intermediate", "needs": "Django"},
    {"name": "Priya M.", "skill": "Java DSA", "level": "Beginner", "needs": "System Design"}
]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/verify', methods=['POST'])
def verify_skill():
    # Simulate AI Verification (Wizard of Oz)
    data = request.json
    score = random.randint(70, 95) # Fake "AI Score"
    return jsonify({"verified": True, "score": score, "level": "Intermediate"})

@app.route('/match', methods=['GET'])
def find_match():
    # Return a random peer to simulate matching logic
    match = random.choice(mock_peers)
    return jsonify(match)

if __name__ == '__main__':
    app.run(debug=True)