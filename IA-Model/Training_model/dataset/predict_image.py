import os
import sys
import numpy as np
import tensorflow as tf

CLASS_NAMES = [
    "Carton",
    "Paper_and_Cardboard",
    "Plastics",
    "Textiles",
    "Wood"
]

IMG_SIZE = (224, 224)

CURRENT_DIR = os.path.dirname(__file__)
PROJECT_ROOT = os.path.abspath(os.path.join(CURRENT_DIR, ".."))

MODEL_PATH = os.path.join(PROJECT_ROOT, "mobilenet_trash_model.h5")

if not os.path.exists(MODEL_PATH):
    print("Model not found:", MODEL_PATH)
    sys.exit()

if len(sys.argv) < 2:
    print("Please give image path.")
    print("Example:")
    print("python dataset/predict_image.py test_images/plastic_test.jpg")
    sys.exit()

IMAGE_PATH = sys.argv[1]

if not os.path.exists(IMAGE_PATH):
    print("Image not found:", IMAGE_PATH)
    sys.exit()

from tensorflow.keras.applications.mobilenet_v2 import preprocess_input

model = tf.keras.models.load_model(
    MODEL_PATH,
    compile=False,
    safe_mode=False,
    custom_objects={
        "preprocess_input": preprocess_input
    }
)

img = tf.keras.utils.load_img(
    IMAGE_PATH,
    target_size=IMG_SIZE
)

img_array = tf.keras.utils.img_to_array(img)
img_array = np.expand_dims(img_array, axis=0)

predictions = model.predict(img_array)

predicted_index = np.argmax(predictions[0])
predicted_class = CLASS_NAMES[predicted_index]
confidence = predictions[0][predicted_index] * 100

print("\nPrediction result:")
print("------------------")
print("Image:", IMAGE_PATH)
print("Predicted class:", predicted_class)
print(f"Confidence: {confidence:.2f}%")

print("\nAll probabilities:")
for class_name, probability in zip(CLASS_NAMES, predictions[0]):
    print(f"{class_name}: {probability * 100:.2f}%")
