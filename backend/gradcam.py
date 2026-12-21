import torch
import numpy as np
import cv2
from PIL import Image
from torchvision import transforms

from model_loader import model, DEVICE, CLASS_NAMES


# Same preprocessing used by the trained model
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])


class GradCAM:
    def __init__(self, model):
        self.model = model

        self.activations = None
        self.gradients = None

        # Last convolutional feature layer of EfficientNet-B0
        self.target_layer = self.model.features[-1]

        self.forward_handle = self.target_layer.register_forward_hook(
            self.save_activation
        )

        self.backward_handle = self.target_layer.register_full_backward_hook(
            self.save_gradient
        )

    def save_activation(self, module, input, output):
        self.activations = output.detach()

    def save_gradient(self, module, grad_input, grad_output):
        self.gradients = grad_output[0].detach()

    def generate(self, image_tensor, target_class=None):

        self.model.zero_grad()

        # Forward pass
        output = self.model(image_tensor)

        probabilities = torch.softmax(output, dim=1)

        # If no target class is provided,
        # explain the model's predicted class
        if target_class is None:
            target_class = torch.argmax(output, dim=1).item()

        # Score for target class
        score = output[:, target_class]

        # Backward pass
        score.backward()

        # Get activations and gradients
        activations = self.activations
        gradients = self.gradients

        # Global average pooling of gradients
        weights = gradients.mean(dim=(2, 3), keepdim=True)

        # Weighted combination of feature maps
        cam = (weights * activations).sum(dim=1, keepdim=True)

        # ReLU
        cam = torch.relu(cam)

        # Remove batch/channel dimensions
        cam = cam.squeeze().cpu().numpy()

        # Normalize CAM
        cam -= cam.min()

        if cam.max() != 0:
            cam /= cam.max()

        return cam, target_class, probabilities


def generate_gradcam(image_path, output_path):

    # Load image
    original_image = Image.open(image_path).convert("RGB")

    # Prepare image for model
    image_tensor = transform(original_image)
    image_tensor = image_tensor.unsqueeze(0).to(DEVICE)

    # Generate Grad-CAM
    gradcam = GradCAM(model)

    cam, predicted_class, probabilities = gradcam.generate(
        image_tensor
    )

    # Convert original image to numpy
    original = np.array(original_image)

    # OpenCV uses BGR
    original_bgr = cv2.cvtColor(original, cv2.COLOR_RGB2BGR)

    # Resize CAM to original image size
    heatmap = cv2.resize(
        cam,
        (original_bgr.shape[1], original_bgr.shape[0])
    )

    # Convert to 8-bit
    heatmap = np.uint8(255 * heatmap)

    # Create heatmap
    heatmap = cv2.applyColorMap(
        heatmap,
        cv2.COLORMAP_JET
    )

    # Overlay heatmap on original image
    overlay = cv2.addWeighted(
        original_bgr,
        0.6,
        heatmap,
        0.4,
        0
    )
    # Save result
    cv2.imwrite(output_path, overlay)

    return {
        "prediction": CLASS_NAMES[predicted_class],
        "confidence": float(
            probabilities[0, predicted_class].item()
        ),
        "probabilities": {
            CLASS_NAMES[i]: float(probabilities[0, i].item())
            for i in range(len(CLASS_NAMES))
        },
        "output_path": output_path
    }