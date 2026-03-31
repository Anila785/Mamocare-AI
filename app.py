from flask import Flask, render_template, request, redirect
import numpy as np
from PIL import Image
import os
import uuid
import tensorflow as tf

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# ===== LOAD MODEL ===== #
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D, Dropout
from tensorflow.keras.models import Model

base_model = MobileNetV2(
    input_shape=(128,128,3),
    include_top=False,
    weights=None
)
base_model.trainable = False

x = base_model.output
x = GlobalAveragePooling2D()(x)
x = Dense(128, activation='relu')(x)
x = Dropout(0.5)(x)
predictions = Dense(3, activation='softmax')(x)

model = Model(inputs=base_model.input, outputs=predictions)
model.load_weights("model/model.weights.h5")

classes = ["Benign", "Malignant", "Normal"]

# ===== ROUTES ===== #

@app.route('/')
def home():
    return redirect('/login')

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        return redirect('/questions')
    return render_template('login.html')

@app.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        return redirect('/login')
    return render_template('register.html')

@app.route('/questions', methods=['GET','POST'])
def questions():
    if request.method == 'POST':
        return redirect('/upload')
    return render_template('question.html')

@app.route('/upload')
def upload():
    return render_template('upload.html')

@app.route('/predict', methods=['POST'])
def predict():

    file = request.files['file']
    filename = str(uuid.uuid4()) + ".jpg"
    filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
    file.save(filepath)

    img = Image.open(filepath).convert('RGB')
    img = img.resize((128,128))

    img_array = np.array(img)/255.0
    img_array = np.expand_dims(img_array, axis=0)

    prediction = model.predict(img_array)

    predicted_class = classes[np.argmax(prediction)]

    return render_template("result.html", prediction=predicted_class)

@app.route('/mamomart')
def mamomart():
    return render_template('mamomart.html')

@app.route('/logout')
def logout():
    return redirect('/login')

if __name__ == "__main__":
    app.run(debug=True, port=5002)