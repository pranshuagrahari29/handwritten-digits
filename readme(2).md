# 🚀 Handwritten Digit Classification using Flask & TensorFlow using Flask & TensorFlow

A simple web application that predicts handwritten digits (0-9) using a trained MNIST deep learning model. Users can upload an image of a digit and receive a prediction instantly.

---

## 🚀 Features
- Upload handwritten digit images (.jpg, .png)
- Real-time prediction using a trained model
- Simple and clean Flask web interface
- Lightweight and easy to deploy

---

## 🗂 Project Structure
```
project/
│── app.py
│── digit_model.h5
│── requirements.txt
└── templates/
     └── index.html
```

---

## ⚙️ Installation

### 1. Clone the repository
```bash
git clone <your-repository-url>
cd project
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

If `requirements.txt` is missing, install manually:
```bash
pip install flask tensorflow pillow numpy
```

---

## 🧠 Model Training (Optional)
If you train your own MNIST model:
```python
model.save("digit_model.h5")
```
Place the generated `digit_model.h5` file inside the project folder.

---

## ▶️ Run the Application
```bash
python app.py
```
Open the browser:
```
http://127.0.0.1:5000/
```
Upload an image → Get the prediction.

---

## 🖥 How It Works
1. User uploads an image
2. Flask sends the image to the TensorFlow model
3. Image is processed:
   - Converted to grayscale
   - Resized to 28×28 pixels
   - Normalized
4. Model predicts the digit (0–9)
5. Output displayed on the webpage

---

## 🌐 Deploying on Render (Free Hosting)

1. Push project to GitHub
2. Add `requirements.txt` and `Procfile`
3. On Render → New Web Service
4. Build command:
```
pip install -r requirements.txt
```
5. Start command:
```
gunicorn app:app
```

---

## 📦 Procfile
```
web: gunicorn app:app
```

---

## 🤝 Contributing
Pull requests and suggestions are welcome.

---

## 📄 License
Free to use for learning and development.

