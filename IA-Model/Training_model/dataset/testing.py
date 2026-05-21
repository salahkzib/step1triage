import cv2 as cv
from preprocessing import Preprocessing
#import predict_image
import os
from pathlib import Path

#folder_path = Path("C:\Users\Ism Ail\OneDrive\Desktop\project\step1triage\IA-Model\Training_model\test_images")
folder_path = R"C:\Users\Ism Ail\OneDrive\Desktop\project\step1triage\IA-Model\Training_model\test_images"
i = 0
paths = [f for f in os.listdir(folder_path) if os.path.join(folder_path, f)]
while i < len(paths):
    Collection = Preprocessing.GetData(Preprocessing, paths[i], fR"C:\Users\Ism Ail\OneDrive\Desktop\project\step1triage\IA-Model\Training_model\dataset\PathUsed{i}")


