# Period Prediction Healthcare App

A comprehensive Flutter application for women's health tracking, featuring period prediction, symptom logging, and personalized health insights using machine learning.

## Features

### 🗓️ Period Tracking & Prediction
- Interactive calendar for marking period dates
- Unlimited date selection (no artificial limits)
- Machine learning-powered cycle predictions
- Historical data analysis for improved accuracy
- Visual prediction markers on calendar

### 🤖 AI-Powered Predictions
- ML model trained on PCOS dataset
- Personalized predictions based on user health data
- Confidence scoring for prediction reliability
- Cycle length calculations from historical data

### 📊 Health Analytics
- Cycle regularity analysis
- Fertile window predictions
- Health insights and recommendations
- Symptom tracking and correlation

### 🔔 Smart Reminders
- Customizable period reminders
- Notification timing options (1 day before, 2 days before, etc.)
- Automatic reminder updates based on predictions

### 💾 Data Persistence
- Secure local storage using SharedPreferences
- Data export capabilities
- Privacy-focused design

## Project Structure

```
workingappovio/
├── Newapp/                          # Flutter application
│   ├── lib/
│   │   ├── common/                  # Shared widgets and utilities
│   │   ├── services/                # Business logic services
│   │   │   ├── period_storage_service.dart
│   │   │   ├── cycle_prediction_service.dart
│   │   │   ├── period_prediction_service.dart
│   │   │   ├── reminder_service.dart
│   │   │   └── notification_service.dart
│   │   └── view/                    # UI screens
│   │       ├── main_tab/
│   │       │   ├── enhanced_calendar_screen.dart
│   │       │   ├── prediction_display_widget.dart
│   │       │   └── symptom_logging_screen.dart
│   │       ├── home/
│   │       └── profile/
│   ├── assets/                      # Images and data files
│   └── pubspec.yaml
├── flask_backend.py                 # Python ML prediction server
├── period_prediction_model.pkl      # Trained ML model
├── train_period_model_final.py      # Model training script
├── explore_data.py                  # Data analysis utilities
└── requirements.txt                 # Python dependencies
```

## Technology Stack

### Frontend (Flutter)
- **Framework**: Flutter 3.6+
- **Language**: Dart
- **Key Packages**:
  - `table_calendar`: Calendar widget
  - `shared_preferences`: Local data storage
  - `http`: API communication
  - `flutter_local_notifications`: Push notifications
  - `provider`: State management

### Backend (Python)
- **Framework**: Flask with CORS
- **ML Library**: scikit-learn (Random Forest)
- **Data Processing**: pandas, numpy
- **Model Storage**: joblib

## Installation & Setup

### Prerequisites
- Flutter SDK (3.6+)
- Python 3.8+
- Windows Developer Mode enabled (for Windows development)

### Flutter App Setup
```bash
cd Newapp
flutter pub get
flutter run --debug --device-id=windows
```

### Python Backend Setup
```bash
pip install -r requirements.txt
python flask_backend.py
```

## Usage

1. **Launch the App**: Run the Flutter application
2. **Complete Profile**: Fill in health information for personalized predictions
3. **Track Periods**: Use the calendar to mark period dates
4. **View Predictions**: See AI-powered cycle predictions and insights
5. **Set Reminders**: Configure notifications for upcoming periods

## Machine Learning Model

The prediction model uses a Random Forest classifier trained on PCOS dataset with features including:
- Age
- BMI
- PCOS indicators (hair growth, skin darkening, etc.)
- Hormone levels (AMH, LH, FSH)
- Historical cycle data

## Data Privacy

- All data stored locally on device
- No data sent to external servers except for ML predictions
- User health data handled with care and privacy

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make changes with proper testing
4. Submit a pull request

## License

This project is for educational and personal use.

## Support

For issues or questions, please check the TODO.md file for current development status or create an issue in the repository.
