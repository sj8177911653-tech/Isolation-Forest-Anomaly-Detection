# Interactive Anomaly Detection System Using Isolation Forest

## Project Overview
This project is an interactive web-based anomaly detection system using the Isolation Forest machine learning algorithm.

## Features
- CSV dataset upload
- Isolation Forest anomaly detection
- Adjustable contamination parameter
- Adjustable number of estimators
- Interactive Plotly scatter visualization
- Normal and anomaly record counts
- Detection results table
- Sample dataset download

## Technologies Used
- Python
- Flask
- Pandas
- NumPy
- Scikit-learn
- HTML
- CSS
- JavaScript
- Plotly.js

## Machine Learning Algorithm
Isolation Forest is an unsupervised machine learning algorithm used to identify unusual data points. It isolates anomalies by randomly selecting features and split values.

## Installation

1. Clone the repository.
2. Create a virtual environment.
3. Install dependencies.

\\\ash
pip install -r requirements.txt
\\\

## Run Application

\\\ash
python app.py
\\\

Open http://127.0.0.1:5000 in your browser.

## Dataset
The project includes a sample CSV dataset containing two numeric features.

## Deployment
The application can be deployed using Render with the following commands:

Build Command:
pip install -r requirements.txt

Start Command:
gunicorn app:app

## Results
The sample dataset contains 530 records:
- Normal Records: 503
- Anomalies: 27

## Conclusion
The project demonstrates how Isolation Forest can detect anomalous records through an interactive web dashboard.
