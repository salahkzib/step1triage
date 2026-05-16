import os

os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"

import warnings
warnings.filterwarnings("ignore")

import sys
import json
import time
import numpy as np
import tensorflow as tf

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
    with open(CLASS_NAMES_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def load_trained_model():
    return tf.keras.models.load_model(MODEL_PATH, compile=False)


def prepare_matrix(matrix):
    """
    Accept matrix with shape:
    - (224, 224, 3)
    - (1, 224, 224, 3)
    - any image size like (480, 640, 3), it will resize it
    """

    matrix = np.array(matrix, dtype=np.float32)

    # If values are between 0 and 1, convert them to 0 - 255
    # Because your model already has Rescaling inside it
    if matrix.max() <= 1.0:
        matrix = matrix * 255.0

    # If matrix is one image: (height, width, 3)
    if matrix.ndim == 3:
        # Resize only if needed
        if matrix.shape[0] != 224 or matrix.shape[1] != 224:
            matrix = tf.image.resize(matrix, IMG_SIZE).numpy()

        # Add batch dimension: (1, 224, 224, 3)
        matrix = np.expand_dims(matrix, axis=0)

    # If matrix is already batch: (number_images, height, width, 3)
    elif matrix.ndim == 4:
        if matrix.shape[1] != 224 or matrix.shape[2] != 224:
            matrix = tf.image.resize(matrix, IMG_SIZE).numpy()

    else:
        raise ValueError(
            f"Invalid matrix shape: {matrix.shape}. "
            "Expected (224,224,3) or (1,224,224,3)."
        )

    return matrix.astype(np.float32)


def predict_from_matrix(model, class_names, matrix):
    matrix = prepare_matrix(matrix)

    start_time = time.perf_counter()

    predictions = model.predict(matrix, verbose=0)

    end_time = time.perf_counter()
    detection_time = end_time - start_time

    results = []

    for prediction in predictions:
        best_index = int(np.argmax(prediction))
        best_confidence = float(prediction[best_index])
        best_class = class_names[best_index]

        if best_confidence < UNKNOWN_THRESHOLD:
            final_class = "other"
        else:
            final_class = best_class

        results.append({
            "class": final_class,
            "confidence": best_confidence,
            "detection_seconds": detection_time / len(predictions),
            "detection_ms": (detection_time / len(predictions)) * 1000
        })

    return results


def main(matrix_path):
    print("Loading model...")
    model = load_trained_model()
    class_names = load_class_names()
    print("Model loaded successfully.")
    print("Classes:", class_names)

    # Warm-up: first detection is slower
    dummy = np.zeros((1, 224, 224, 3), dtype=np.float32)
    model.predict(dummy, verbose=0)

    # Load matrix from .npy file
    matrix = np.load(matrix_path)

    print("\nMatrix received.")
    print("Matrix shape:", matrix.shape)
    print("Matrix dtype:", matrix.dtype)

    results = predict_from_matrix(model, class_names, matrix)

    print("\nFinal result:")
    for result in results:
        print(f"Class: {result['class']}")
        print(f"Confidence: {result['confidence']:.2%}")
        print(f"Detection time: {result['detection_seconds']:.4f} seconds")
        print(f"Detection time: {result['detection_ms']:.2f} ms")
        print("-" * 40)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage:")
        print("python .\\dataset\\predict_from_matrix.py .\\test_matrices\\test5.npy")
        sys.exit(1)

    matrix_path = sys.argv[1]
    main(matrix_path)