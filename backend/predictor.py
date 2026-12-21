import torch
from PIL import Image
from torchvision import transforms

from model_loader import model, DEVICE, CLASS_NAMES


# Same preprocessing used during validation/testing
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])


def predict_image(image_path):
    # Load image
    image = Image.open(image_path).convert("RGB")

    # Preprocess
    image_tensor = transform(image).unsqueeze(0).to(DEVICE)

    # Prediction
    with torch.no_grad():
        outputs = model(image_tensor)
        probabilities = torch.softmax(outputs, dim=1)

    # Get predicted class
    predicted_index = torch.argmax(probabilities, dim=1).item()
    predicted_class = CLASS_NAMES[predicted_index]
    confidence = probabilities[0][predicted_index].item()

    # All class probabilities
    class_probabilities = {
        CLASS_NAMES[i]: float(probabilities[0][i])
        for i in range(len(CLASS_NAMES))
    }

    return {
        "prediction": predicted_class,
        "confidence": confidence,
        "probabilities": class_probabilities
    }