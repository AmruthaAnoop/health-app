import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error
import joblib

# Load the PCOS dataset
df = pd.read_excel('Newapp/assets/dataset/PCOS_data_without_infertility.xlsx', sheet_name='Full_new')

# Select relevant features for period prediction
features = [' Age (yrs)', 'PCOS (Y/N)', 'BMI', 'Weight gain(Y/N)', 'hair growth(Y/N)',
           'Skin darkening (Y/N)', 'Hair loss(Y/N)', 'Pimples(Y/N)', 'AMH(ng/mL)',
           'LH(mIU/mL)', 'FSH(mIU/mL)', 'FSH/LH']

# Target variable: Cycle length (days)
target = 'Cycle length(days)'

# Prepare data
X = df[features]
y = df[target]

# Handle missing values properly
numeric_features = [' Age (yrs)', 'BMI', 'AMH(ng/mL)', 'LH(mIU/mL)', 'FSH(mIU/mL)', 'FSH/LH']
X[numeric_features] = X[numeric_features].fillna(X[numeric_features].mean())
X = X.fillna(0)  # Fill remaining categorical with 0
y = y.fillna(y.mean())

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train Random Forest model
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluate model
y_pred = model.predict(X_test)
mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))

print(f"Model Performance:")
print(f"MAE: {mae:.2f} days")
print(f"RMSE: {rmse:.2f} days")

# Save the model
joblib.dump(model, 'period_prediction_model.pkl')
print("Model saved as 'period_prediction_model.pkl'")

# Feature importance
feature_importance = pd.DataFrame({
    'feature': features,
    'importance': model.feature_importances_
}).sort_values('importance', ascending=False)

print("\nFeature Importance:")
print(feature_importance)
