from flask import Flask, render_template, request
import tensorflow as tf
import numpy as np
from PIL import Image

app = Flask(__name__)
model = tf.keras.models.load_model(r"C:\Users\Pranshu Agrahari\OneDrive\Desktop\handwritting\mnist_model.h5")


# Preprocess Function
def preprocess(image):
    image = image.convert("L")          # grayscale
    image = image.resize((28, 28))      # MNIST size
    img = np.array(image)
    img = img.astype("float32") / 255.0
    return img.reshape(1, 28, 28)


# Home Page Route
@app.route("/")
def home():
    return render_template("index.html")


# Predict Route
@app.route("/predict", methods=["POST"])
def predict():
    file = request.files["image"]
    image = Image.open(file)

    processed = preprocess(image)
    prediction = model.predict(processed)
    digit = int(np.argmax(prediction))

    return render_template("index.html", prediction_text=f"Predicted Digit: {digit}")


if __name__ == "__main__":
    app.run(debug=True)
