import joblib
import pandas as pd
import numpy as np

class PeriodPredictionService:
    def __init__(self, model_path='period_prediction_model.pkl'):
        try:
            self.model = joblib.load(model_path)
            self.features = [' Age (yrs)', 'PCOS (Y/N)', 'BMI', 'Weight gain(Y/N)', 'hair growth(Y/N)',
                           'Skin darkening (Y/N)', 'Hair loss(Y/N)', 'Pimples(Y/N)', 'AMH(ng/mL)',
                           'LH(mIU/mL)', 'FSH(mIU/mL)', 'FSH/LH']
        except FileNotFoundError:
            print("Model not found. Please train the model first.")
            self.model = None

    def predict_cycle_length(self, user_data):
        """
        Predict menstrual cycle length based on user data

        Args:
            user_data (dict): Dictionary containing user health data

        Returns:
            dict: Prediction results with cycle length and confidence
        """
        if self.model is None:
            return {"error": "Model not loaded"}

        # Prepare input data
        input_data = pd.DataFrame([user_data])[self.features]

        # Make prediction
        prediction = self.model.predict(input_data)[0]

        # Calculate confidence based on feature values
        confidence = self._calculate_confidence(user_data)

        return {
            "predicted_cycle_length": round(prediction, 1),
            "confidence_score": confidence,
            "unit": "days",
            "interpretation": self._interpret_prediction(prediction, confidence)
        }

    def _calculate_confidence(self, user_data):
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

    def _interpret_prediction(self, prediction, confidence):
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

    def get_feature_importance(self):
        """Return feature importance if model is loaded"""
        if self.model is None:
            return {"error": "Model not loaded"}

        return {
            feature: importance
            for feature, importance in zip(self.features, self.model.feature_importances_)
        }

# Example usage
if __name__ == "__main__":
    service = PeriodPredictionService()

    # Example user data
    sample_data = {
        ' Age (yrs)': 28,
        'PCOS (Y/N)': 0,
        'BMI': 22.5,
        'Weight gain(Y/N)': 0,
        'hair growth(Y/N)': 0,
        'Skin darkening (Y/N)': 0,
        'Hair loss(Y/N)': 0,
        'Pimples(Y/N)': 0,
        'AMH(ng/mL)': 2.5,
        'LH(mIU/mL)': 5.0,
        'FSH(mIU/mL)': 6.0,
        'FSH/LH': 1.2
    }

    result = service.predict_cycle_length(sample_data)
    print("Prediction Result:", result)
