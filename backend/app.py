from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import os

app = Flask(__name__)
CORS(app) # Enable CORS for all routes so our frontend can access it

# Load the Scikit-Learn AI model
model_path = os.path.join(os.path.dirname(__file__), 'ebola_model.pkl')
print(f"Loading AI Model from {model_path}...")
try:
    with open(model_path, 'rb') as f:
        model = pickle.load(f)
    print("AI Model Loaded Successfully! Live Server Ready.")
except Exception as e:
    print(f"Warning: Could not load model. Error: {e}")
    print("Make sure you run 'python train_model.py' first!")
    model = None

@app.route('/predict', methods=['POST'])
def predict():
    if model is None:
        return jsonify({'success': False, 'error': 'Model not trained. Run train_model.py first.'}), 500
        
    try:
        data = request.json
        temp = float(data.get('temp'))
        platelets = float(data.get('platelets'))
        wbc = float(data.get('wbc'))
        ast = float(data.get('ast'))
        creatinine = float(data.get('creatinine'))

        # Prepare input for scikit-learn
        # The column order MUST match the training phase: ['Temperature', 'Platelets', 'WBC', 'AST', 'Creatinine']
        features = [[temp, platelets, wbc, ast, creatinine]]
        
        # Predict class and probability
        pred_class = model.predict(features)[0]
        probabilities = model.predict_proba(features)[0]
        
        # probabilities is an array like [prob_0, prob_1]
        risk_probability = probabilities[1] * 100 # percentage

        return jsonify({
            'success': True,
            'is_ebola': bool(pred_class),
            'risk_probability': risk_probability,
            'message': 'Prediction generated successfully via Python ML.'
        })

    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
