import os
import time

os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"

import warnings
warnings.filterwarnings("ignore")

import sys
import json
import numpy as np
import tensorflow as tf
from tensorflow.keras.preprocessing import image

tf.get_logger().setLevel("ERROR")

# =========================
# Paths
# =========================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(os.path.dirname(BASE_DIR), "mobilenet_trash_model.keras")
CLASS_NAMES_PATH = os.path.join(os.path.dirname(BASE_DIR), "class_names.json")

# =========================
# Settings
# =========================
IMG_SIZE = (224, 224)
UNKNOWN_THRESHOLD = 0.70


def load_class_names():
    if not os.path.exists(CLASS_NAMES_PATH):
        raise FileNotFoundError(
            f"class_names.json not found: {CLASS_NAMES_PATH}\n"
            "Run this command first:\n"
            "python .\\dataset\\test.py"
        )

    with open(CLASS_NAMES_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def load_trained_model():
    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(
            f"Model not found: {MODEL_PATH}\n"
            "Run this command first:\n"
            "python .\\dataset\\test.py"
        )

    return tf.keras.models.load_model(MODEL_PATH, compile=False)


def prepare_image(img_path):
    if not os.path.exists(img_path):
        raise FileNotFoundError(f"Image not found: {img_path}")

    img = image.load_img(img_path, target_size=IMG_SIZE)
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)

    # Do not preprocess here.
    # The model already has Rescaling inside it.
    return img_array


def predict_image(img_path):
    model = load_trained_model()
    class_names = load_class_names()

    model_classes = model.output_shape[-1]

    print("Model output classes:", model_classes)
    print("Class names count:", len(class_names))
    print("Class names:", class_names)

    if model_classes != len(class_names):
        raise ValueError(
            "\nERROR: Model classes and class_names.json are not the same.\n"
            f"Model predicts: {model_classes} classes\n"
            f"class_names.json has: {len(class_names)} classes\n\n"
            "Run this command again:\n"
            "python .\\dataset\\test.py\n"
        )

    img_array = prepare_image(img_path)

    

    predictions = model.predict(img_array, verbose=0)[0]

    

    best_index = int(np.argmax(predictions))
    best_confidence = float(predictions[best_index])
    best_class = class_names[best_index]

    print("\nPrediction scores:")
    for name, score in zip(class_names, predictions):
        print(f"{name}: {score:.4f}")

    print("\nFinal result:")

    if best_confidence < UNKNOWN_THRESHOLD:
        print("Class: other")
        print(f"Confidence: {best_confidence:.2%}")
        return {
            "class": "other",
            "confidence": best_confidence
        }

    print(f"Class: {best_class}")
    print(f"Confidence: {best_confidence:.2%}")

    return {
        "class": best_class,
        "confidence": best_confidence
    }


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage:")
        print("python .\\dataset\\predict_image.py .\\test_images\\image.jpg")
        sys.exit(1)

    image_path = sys.argv[1]
    predict_image(image_path)