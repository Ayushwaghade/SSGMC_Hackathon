import pandas as pd
import numpy as np
import joblib
import logging
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestRegressor
from flask import Flask, request, jsonify

# Set up logging
logging.basicConfig(level=logging.INFO)

# Load the dataset
df = pd.read_csv("job_data.csv")  # Replace with your actual CSV file
df.dropna(inplace=True)  # Drop missing values

# Encoding categorical variables
le_district = LabelEncoder()
le_branch = LabelEncoder()

df['district_encoded'] = le_district.fit_transform(df['district'])
df['branch_encoded'] = le_branch.fit_transform(df['branch'])

# Features and target variable
X = df[['district_encoded', 'branch_encoded']]
y = df['num_jobs']  # Ensure your CSV has a 'num_jobs' column

# Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Model Optimization: Hyperparameter Tuning
param_grid = {'n_estimators': [50, 100, 200], 'max_depth': [None, 10, 20]}
rf = RandomForestRegressor(random_state=42)
grid_search = GridSearchCV(rf, param_grid, cv=5, scoring='neg_mean_squared_error', n_jobs=-1)
grid_search.fit(X_train, y_train)

# Get the best model
best_model = grid_search.best_estimator_

# Save the trained model
joblib.dump(best_model, "job_model.pkl")
joblib.dump(le_district, "le_district.pkl")
joblib.dump(le_branch, "le_branch.pkl")

# Flask API for Job Prediction
app = Flask(__name__)

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        district = data.get('district', "").strip()
        branch = data.get('branch', "").strip()

        # Load model and encoders
        model = joblib.load("job_model.pkl")
        le_district = joblib.load("le_district.pkl")
        le_branch = joblib.load("le_branch.pkl")

        # Convert input values using Label Encoders
        if district in le_district.classes_ and branch in le_branch.classes_:
            district_encoded = le_district.transform([district])[0]
            branch_encoded = le_branch.transform([branch])[0]

            # Predict job count
            prediction = model.predict([[district_encoded, branch_encoded]])
            result = {'predicted_jobs': int(prediction[0])}
        else:
            result = {'error': 'District or Branch not found in data'}

        # Log request and response
        logging.info(f"Request: {data} -> Response: {result}")
        return jsonify(result)

    except Exception as e:
        logging.error(f"Error: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    app.run(debug=True)
