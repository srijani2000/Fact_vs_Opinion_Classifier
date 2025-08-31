from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
import os
from datetime import datetime
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

# Configure Gemini API
def configure_genai():
    api_key = app.config['GEMINI_API_KEY']
    if not api_key or api_key == 'YOUR_GEMINI_API_KEY_HERE':
        raise ValueError("Please set your GEMINI_API_KEY in environment variables or config.py")
    
    genai.configure(api_key=api_key)
    return genai.GenerativeModel('gemini-1.5-flash')

# Initialize the model
model = configure_genai()

def classify_statement(statement):
    """Classify a statement as Fact or Opinion using Gemini"""
    prompt = f"""
    Analyze the following statement and classify it as either "FACT" or "OPINION".
    
    Statement: "{statement}"
    
    Please provide your response in the following format:
    Classification: [FACT/OPINION]
    Reasoning: [Your detailed reasoning explaining why this is a fact or opinion]
    
    Guidelines:
    - FACTS are statements that can be proven true or false with evidence
    - OPINIONS are statements that express personal beliefs, feelings, or judgments
    - Be thorough in your reasoning
    """
    
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/classify', methods=['POST'])
def classify():
    data = request.get_json()
    statement = data.get('statement', '').strip()
    
    if not statement:
        return jsonify({'error': 'Please provide a statement to classify'})
    
    # Classify the statement
    result = classify_statement(statement)
    
    # Parse the result
    lines = result.split('\n')
    classification = "Unknown"
    reasoning = result
    
    for line in lines:
        if line.startswith('Classification:'):
            classification = line.replace('Classification:', '').strip()
        elif line.startswith('Reasoning:'):
            reasoning = line.replace('Reasoning:', '').strip()
    
    return jsonify({
        'statement': statement,
        'classification': classification,
        'reasoning': reasoning,
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    })



if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
