import torch
import torch.nn as nn
from torchvision.models import efficientnet_b0


# Device
DEVICE = torch.device("cpu")

# Class names
CLASS_NAMES = ["NORMAL", "BACTERIAL", "VIRAL"]

# Create the same architecture used during training
model = efficientnet_b0(weights=None)

model.classifier = nn.Sequential(
    nn.Dropout(p=0.3),
    nn.Linear(1280, 3)
)

# Load trained checkpoint
checkpoint_path = "models/3_CLASSES_PNEUMONIA.pth"

checkpoint = torch.load(
    checkpoint_path,
    map_location=DEVICE
)

# Load trained weights
model.load_state_dict(checkpoint["model_state_dict"])

# Evaluation mode
model.to(DEVICE)
model.eval()

print("Model loaded successfully!")
print("Classes:", CLASS_NAMES)
print("Device:", DEVICE)
print("Checkpoint epoch:", checkpoint.get("epoch"))