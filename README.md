# 🎗️ MaMoCare – AI-Based Breast Cancer Detection Web App

## 📌 About the Project

MaMoCare is a full-stack web application built to support **early breast cancer detection** using ultrasound images and basic risk assessment.

The idea behind this project is to combine **deep learning with a simple user-friendly interface**, so users can upload medical images and get quick insights along with awareness guidance.

This project was developed as part of my academic work in AI and focuses on solving a **real-world healthcare problem**.

---

##  How the AI Model Works

The prediction system is based on a **Convolutional Neural Network (CNN)** trained on a breast ultrasound dataset.

###  Model Details:

* Model Type: **CNN (Deep Learning)**
* Framework: **TensorFlow / Keras**
* Input: Ultrasound images
* Output Classes:

  * Benign
  * Malignant
  * Normal

###  Training Process:

* Image preprocessing (resizing, normalization)
* Dataset split (training / validation)
* CNN layers:

  * Convolution layers
  * MaxPooling
  * Flatten
  * Dense layers
* Activation: **ReLU + Softmax**
* Loss Function: **Categorical Crossentropy**
* Optimizer: **Adam**

The trained model is saved and integrated into the Flask backend for real-time predictions.

---

## 🌐 Features

* 🔐 User authentication system (Login & Register)
* 📊 Question-based risk assessment
* 📷 Upload ultrasound images for prediction
* 🧠 AI-based classification (Benign / Malignant / Normal)
* ❤️ Health recommendations based on results
* 🛍️ MaMoMart – awareness & product section

---

## 🛠️ Tech Stack

| Layer    | Technology Used       |
| -------- | --------------------- |
| Frontend | HTML, CSS, JavaScript |
| Backend  | Flask (Python)        |
| AI Model | TensorFlow / Keras    |
| Database | SQLite                |

---

## 📂 Project Structure

```
Mamocare/
│
├── app.py                # Flask backend
├── model/                # Trained model
│   └── model.weights.h5
├── static/               # CSS, JS, Images
├── templates/            # HTML pages
├── uploads/              # Uploaded images (runtime)
```

---

## How to Run Locally

```bash
git clone https://github.com/your-username/Mamocare-AI.git
cd Mamocare-AI

pip install -r requirements.txt
python3 app.py
```

Then open:

```
http://127.0.0.1:5000/
```

## 📸 Screenshots

### 🔐 Login Page
![Login](screenshots/login-page.png)

### ❓ Question Page
![Questions](screenshots/questions-page.png)

### 📤 Upload Page
![Upload](screenshots/upload-page.png)

### 🧠 Results

#### ✅ Benign
![Benign](screenshots/benign-result.png)

#### ⚠️ Malignant
![Malignant](screenshots/malignant-result.png)

#### 🟢 Normal
![Normal](screenshots/normal-result.png)

### 🛒 Mamomart Page
![Mamomart](screenshots/mamomart-page.png)


---

## 🚧 Future Improvements

* Improve model accuracy using larger datasets
* Add Grad-CAM visualization for explainability
* Deploy the application on cloud (Render/AWS)
* Integrate doctor consultation or chat support


## 👨‍💻 Author

**Anila Khan**

---

## ⭐ Note

This project is built for educational and research purposes and should not be used as a substitute for professional medical diagnosis.
