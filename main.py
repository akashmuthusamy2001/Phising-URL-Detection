import os
from flask import Flask, render_template, request
from flask_cors import CORS, cross_origin
import pickle
from features import featureExtraction
import warnings
warnings.filterwarnings("ignore", category=UserWarning, module="sklearn")

app = Flask(__name__)
CORS(app)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


# -----------------------------
# Home page
# -----------------------------
@app.route('/', methods=['GET'])
@cross_origin()
def homePage():
    return render_template('index.html')


# -----------------------------
# Prediction route
# -----------------------------
@app.route('/predict', methods=['POST', 'GET'])
@cross_origin()
def predict():
    if request.method == 'POST':
        try:
            web_link = str(request.form['link']).strip()
            model_choice = int(request.form['model'])

            # Extract features
            data = featureExtraction(web_link)

            # Select model file
            if model_choice == 1:
                filename = os.path.join(BASE_DIR, 'DecisionTree.pickle')
                model_name = 'Decision Tree'
            else:
                filename = os.path.join(BASE_DIR, 'RandomForest.pickle')
                model_name = 'Random Forest'

            if not os.path.exists(filename):
                return f"Model file not found: {filename}"

            # Load and predict
            with open(filename, 'rb') as f:
                loaded_model = pickle.load(f)

            prediction = loaded_model.predict([data])[0]

            # 1 = legitimate, 0 = phishing
            if prediction == 1:
                result = "Legitimate Website"
                pred = True
            else:
                result = "Phishing Website"
                pred = False

            return render_template(
                'result.html',
                pred=pred,
                result=result,
                link=web_link,
                model_name=model_name
            )

        except Exception as e:
            return f"Error: {str(e)}"

    return render_template('index.html')


# -----------------------------
# Run app
# -----------------------------
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)
