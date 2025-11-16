from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import pandas as pd
import numpy as np

app = Flask(__name__)
CORS(app)  # Enable CORS for Flutter app

# Load the trained model
try:
    model = joblib.load('period_prediction_model.pkl')
    features = [' Age (yrs)', 'PCOS (Y/N)', 'BMI', 'Weight gain(Y/N)', 'hair growth(Y/N)',
               'Skin darkening (Y/N)', 'Hair loss(Y/N)', 'Pimples(Y/N)', 'AMH(ng/mL)',
               'LH(mIU/mL)', 'FSH(mIU/mL)', 'FSH/LH']
    print("Model loaded successfully")
except FileNotFoundError:
    print("Model not found. Please train the model first.")
    model = None

@app.route('/predict', methods=['POST'])
def predict():
    if model is None:
        return jsonify({"error": "Model not loaded"}), 500

    try:
        data = request.get_json()

        # Map Flutter data to model features
        input_data = {
            ' Age (yrs)': data.get('age', 25),
            'PCOS (Y/N)': 1 if data.get('hasPCOS', False) else 0,
            'BMI': data.get('bmi', 22.0),
            'Weight gain(Y/N)': 1 if data.get('weightGain', False) else 0,
            'hair growth(Y/N)': 1 if data.get('hairGrowth', False) else 0,
            'Skin darkening (Y/N)': 1 if data.get('skinDarkening', False) else 0,
            'Hair loss(Y/N)': 1 if data.get('hairLoss', False) else 0,
            'Pimples(Y/N)': 1 if data.get('pimples', False) else 0,
            'AMH(ng/mL)': data.get('amh', 2.5),
            'LH(mIU/mL)': data.get('lh', 5.0),
            'FSH(mIU/mL)': data.get('fsh', 6.0),
            'FSH/LH': data.get('fshLhRatio', 1.2)
        }

        # Process logged period dates if available
        period_dates = data.get('period_dates', [])
        cycle_adjustment = 0.0
        historical_confidence = 0.0

        if period_dates:
            try:
                # Convert ISO strings to datetime
                dates = pd.to_datetime(period_dates)
                dates = dates.sort_values()

                if len(dates) >= 2:
                    # Calculate cycle lengths
                    cycle_lengths = []
                    for i in range(1, len(dates)):
                        diff = (dates.iloc[i] - dates.iloc[i-1]).days
                        if 21 <= diff <= 45:  # Valid cycle range
                            cycle_lengths.append(diff)

                    if cycle_lengths:
                        avg_cycle = np.mean(cycle_lengths)
                        cycle_adjustment = avg_cycle - 28.0  # Adjustment from standard 28-day cycle
                        historical_confidence = min(len(cycle_lengths) * 0.1, 0.3)  # Up to 30% confidence boost
                        print(f"Historical cycle data: {len(cycle_lengths)} cycles, avg: {avg_cycle:.1f} days")
            except Exception as e:
                print(f"Error processing period dates: {e}")

        # Prepare input for model
        input_df = pd.DataFrame([input_data])[features]

        # Make prediction
        prediction = model.predict(input_df)[0]

        # Adjust prediction based on historical data
        adjusted_prediction = prediction + cycle_adjustment

        # Calculate confidence (boosted by historical data)
        base_confidence = calculate_confidence(input_data)
        confidence = min(base_confidence + historical_confidence, 0.95)

        result = {
            "predicted_cycle_length": round(float(adjusted_prediction), 1),
            "confidence_score": confidence,
            "unit": "days",
            "interpretation": get_interpretation(adjusted_prediction, confidence),
            "historical_cycles_used": len(period_dates) if period_dates else 0
        }

        return jsonify(result)

    except Exception as e:
        return jsonify({"error": str(e)}), 400

def calculate_confidence(user_data):
    """Calculate confidence score based on data completeness and typical ranges"""
    score = 0.5  # Base confidence

    # Check if key PCOS indicators are present
    pcos_indicators = ['hair growth(Y/N)', 'Skin darkening (Y/N)', 'Hair loss(Y/N)', 'Pimples(Y/N)']
    pcos_score = sum(user_data.get(indicator, 0) for indicator in pcos_indicators) / len(pcos_indicators)
    score += pcos_score * 0.2

    # Check hormone levels (if available)
    if 'AMH(ng/mL)' in user_data and user_data['AMH(ng/mL)'] > 0:
        score += 0.1
    if 'LH(mIU/mL)' in user_data and user_data['LH(mIU/mL)'] > 0:
        score += 0.1
    if 'FSH(mIU/mL)' in user_data and user_data['FSH(mIU/mL)'] > 0:
        score += 0.1

    return min(score, 0.95)  # Cap at 95%

def get_interpretation(prediction, confidence):
    """Provide interpretation of the prediction"""
    if prediction < 21:
        cycle_type = "short menstrual cycle"
    elif prediction <= 35:
        cycle_type = "normal menstrual cycle"
    elif prediction <= 45:
        cycle_type = "long menstrual cycle"
    else:
        cycle_type = "very long menstrual cycle"

    confidence_text = "high" if confidence > 0.7 else "moderate" if confidence > 0.5 else "low"

    return f"Predicted {cycle_type} with {confidence_text} confidence. Normal range is typically 21-35 days."

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy", "model_loaded": model is not None})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
