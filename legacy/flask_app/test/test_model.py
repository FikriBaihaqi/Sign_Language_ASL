# test/test_model.py
from utils.pipeline import run_pipeline
import os

# path gambar test
IMAGE_PATH = "static/uploads/test.jpg"

if not os.path.exists(IMAGE_PATH):
    raise FileNotFoundError("Gambar test tidak ditemukan")

result_path, label, confidence = run_pipeline(IMAGE_PATH)

print("===== HASIL PREDIKSI =====")
print("Output image :", result_path)
print("Label        :", label)
print("Confidence   :", round(confidence * 100, 2), "%")
