import json
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split  # Added for validation
from sklearn.metrics import r2_score                  # Added for the score
import joblib

def train_fire_model():
    print("Loading enriched data")
    with open ("enriched_fire_data.json", "r") as f:
        data = json.load(f)

    df = pd.DataFrame(data)
    X = df[['temp', 'humidity', 'wind_speed']]

    # This is your target variable (the "Fire Risk Score")
    y = (df['temp'] * 0.5) + ((100 - df['humidity']) * 0.3) + (df['wind_speed'] * 0.2)

    # --- NEW: Split data into 80% training and 20% testing ---
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = RandomForestRegressor(n_estimators=100)

    print("Training the AI model...")
    model.fit(X_train, y_train) # Training on the 80%

    # --- NEW: Calculate the Accuracy Score ---
    y_pred = model.predict(X_test)
    accuracy_score = r2_score(y_test, y_pred)
    
    joblib.dump(model, 'fire_model.pkl')
    print(f"Success! Model saved with an R-squared score of: {accuracy_score:.4f}")

    # Testing a specific scenario
    test_weather = [[95, 10, 25]]
    prediction = model.predict(test_weather)
    print(f"Test Prediction for Hot/Dry/Windy: {prediction[0]:.2f}% Risk")

if __name__ == "__main__":
    train_fire_model()