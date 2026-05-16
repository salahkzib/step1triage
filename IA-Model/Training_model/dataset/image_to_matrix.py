import os
import sys
import numpy as np
from tensorflow.keras.preprocessing import image

# =========================
# Settings
# =========================
IMG_SIZE = (224, 224)


def image_to_matrix(image_path, output_path):
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Image not found: {image_path}")

    # Load image and resize to 224x224
    img = image.load_img(image_path, target_size=IMG_SIZE)

    # Convert image to matrix
    img_matrix = image.img_to_array(img)

    # Important:
    # Shape will be: (224, 224, 3)
    # Values will be between 0 and 255
    img_matrix = img_matrix.astype(np.float32)

    # Save matrix as .npy file
    np.save(output_path, img_matrix)

    print("Image converted to matrix successfully.")
    print(f"Input image: {image_path}")
    print(f"Output matrix: {output_path}")
    print("Matrix shape:", img_matrix.shape)
    print("Matrix dtype:", img_matrix.dtype)
    print("Min value:", img_matrix.min())
    print("Max value:", img_matrix.max())


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage:")
        print("python .\\dataset\\image_to_matrix.py .\\test_images\\test5.png .\\test_matrices\\test5.npy")
        sys.exit(1)

    image_path = sys.argv[1]
    output_path = sys.argv[2]

    # Create output folder if it does not exist
    output_folder = os.path.dirname(output_path)
    if output_folder and not os.path.exists(output_folder):
        os.makedirs(output_folder)

    image_to_matrix(image_path, output_path)
    