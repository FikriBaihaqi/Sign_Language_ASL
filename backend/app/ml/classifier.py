import json
from pathlib import Path

import torch
from PIL import Image
from torchvision import models, transforms


BACKEND_DIR = Path(__file__).resolve().parents[2]
MODEL_DIR = BACKEND_DIR / "model"
CLASS_NAMES_PATH = MODEL_DIR / "class_names.json"
CNN_MODEL_PATH = MODEL_DIR / "resnet.pth"

device = "cpu"

model = models.resnet50(weights=None)
model.fc = torch.nn.Linear(model.fc.in_features, 120)
model.load_state_dict(torch.load(str(CNN_MODEL_PATH), map_location=device))
model.eval()

with open(CLASS_NAMES_PATH, "r", encoding="utf-8") as file_obj:
    class_names = json.load(file_obj)

transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
])


def classify_image(image_path: str):
    image = Image.open(image_path).convert("RGB")
    image = transform(image).unsqueeze(0)

    with torch.no_grad():
        outputs = model(image)
        probabilities = torch.softmax(outputs, dim=1)
        confidence, prediction = torch.max(probabilities, 1)

    return class_names[prediction.item()], float(confidence.item())
