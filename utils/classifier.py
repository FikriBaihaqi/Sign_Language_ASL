import torch
from torchvision import models, transforms
from PIL import Image
import json

device = "cpu"

model = models.resnet50(weights=None)
model.fc = torch.nn.Linear(model.fc.in_features, 120)
model.load_state_dict(torch.load("model/resnet.pth", map_location=device))
model.eval()

with open("model/class_names.json") as f:
    class_names = json.load(f)  # LIST

transform = transforms.Compose([
    transforms.Resize((224,224)),
    transforms.ToTensor()
])

def classify_image(image_path):
    img = Image.open(image_path).convert("RGB")
    img = transform(img).unsqueeze(0)

    with torch.no_grad():
        outputs = model(img)
        prob = torch.softmax(outputs, dim=1)
        conf, pred = torch.max(prob, 1)

    return class_names[pred.item()], float(conf.item())
