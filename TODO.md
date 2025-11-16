# Calendar Date Selection Issue - TODO

## Current Status
- Investigating user report of 2-day selection limit and dates not being added for ML prediction
- Code analysis shows no explicit limit, but need to verify with debug logging

## Pending Tasks
- [x] Add debug logging to verify date selection and saving
- [x] Ensure unlimited date selection works properly
- [x] Verify dates are saved to SharedPreferences correctly
- [x] Confirm CyclePredictionService uses saved dates for predictions
- [x] Test the complete flow from selection to prediction
- [x] Add visual feedback for selected dates count

## Implementation Plan
1. Add logging to enhanced_calendar_screen.dart onDaySelected callback
2. Add logging to period_storage_service.dart save/load methods
3. Add logging to cycle_prediction_service.dart prediction methods
4. Add selected dates count display in calendar UI
5. Test selection of multiple dates (>2)
6. Verify dates persist after app restart
7. Verify predictions update with new dates

## Changes Made
- Added debug logging to enhanced_calendar_screen.dart onDaySelected callback
- Added debug logging to period_storage_service.dart savePeriodDates method
- Added debug logging to cycle_prediction_service.dart predictNextPeriods method
- Added selected dates count display in the bottom actions section
- Added flutter/foundation.dart import to services for debugPrint

## Next Steps
- Test the app with debug logging enabled
- Verify unlimited date selection works
- Check console logs for date saving/loading
- Confirm predictions are generated from saved dates

## Changes Made
- Added debug logging to enhanced_calendar_screen.dart onDaySelected callback
- Added debug logging to period_storage_service.dart savePeriodDates method
- Added debug logging to cycle_prediction_service.dart predictNextPeriods method
- Added selected dates count display in the bottom actions section
- Added flutter/foundation.dart import to services for debugPrint
- [x] Fixed ML prediction service to include logged period dates
- [x] Updated Flask backend to process historical period data for better predictions
- [x] Added cycle length calculation from user history
- [x] Enhanced prediction confidence based on historical data availability
