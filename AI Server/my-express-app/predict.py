import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'  # 0=all, 1=no INFO, 2=no INFO/WARN, 3=no INFO/WARN/ERROR
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'

import sys
import cv2
import numpy as np
from keras.models import load_model

import tensorflow as tf
# This hides the oneDNN messages specifically
tf.get_logger().setLevel('ERROR')

# Load model once
model = load_model('waste_cnn_model.keras')

def predict(image_path):
    img = cv2.imread(image_path)
    # Check if image was actually loaded
    if img is None:
        print(f"Error: Could not read image at {image_path}")
        return # Stop execution early
    # Your model metadata shows it expects 150x150 RGB
    img = cv2.imread(image_path)
    img = cv2.resize(img, (150, 150))
    img = np.expand_dims(img, axis=0) / 255.0
    
    prediction = model.predict(img, verbose=0)
    
    # Simple binary logic based on common waste datasets
    if prediction[0] > 0.5:
        print("Recycle")
    else:
        print("Organic")

if __name__ == "__main__":
    # Get image path from the Express argument
    if len(sys.argv) > 1:
        predict(sys.argv[1])