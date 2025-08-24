from flask import Flask, render_template, request
import os
from werkzeug.utils import secure_filename
from model import predict_leaf_disease  # <-- import our model logic

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Predefined treatment suggestions (you can expand this)
treatment_data = {
    "Apple___Apple_scab": "Apply fungicide and prune affected leaves.",
    "Apple___Black_rot": "Remove mummified fruit and apply sulfur sprays.",
    "Apple___healthy": "No treatment needed.",
    "Grape___Black_rot": "Use protective fungicides and remove infected leaves.",
    "Tomato___Early_blight": "Use chlorothalonil sprays and rotate crops.",
    "Tomato___healthy": "Healthy. Maintain regular watering and inspection.",
    # Add more...
}


@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    if 'image' not in request.files:
        return "No file part"
    
    file = request.files['image']
    if file.filename == '':
        return "No selected file"
    
    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)

    prediction = predict_leaf_disease(filepath)
    solution = treatment_data.get(prediction, "No treatment info found.")

    return render_template('result.html', image_path=filepath, leaf="Tomato", disease=prediction.split("___")[1], solution=solution)

if __name__ == '__main__':
    if not os.path.exists('uploads'):
        os.mkdir('uploads')
    app.run(debug=True)
