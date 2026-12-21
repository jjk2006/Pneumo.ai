# Pneumo.AI 🫁
### Explainable Pneumonia Classification Using Deep Learning

Pneumo.AI is an AI-based research prototype that analyzes chest X-ray images and classifies them into three categories:

- Normal
- Bacterial Pneumonia
- Viral Pneumonia

The project combines deep learning, explainable AI, and a conversational educational assistant in a web-based interface.

## Features

- Three-class chest X-ray classification.
- EfficientNet-B0 deep learning architecture.
- Grad-CAM visual explanations.
- Prediction confidence and class probability display.
- Flask-based backend.
- Interactive web frontend.
- Local AI assistant powered by Ollama and Gemma 3 (1B).

## Technology Stack

| Component | Technology |
|---|---|
| Deep Learning | PyTorch |
| Model | EfficientNet-B0 |
| Explainable AI | Grad-CAM |
| Backend | Flask |
| Frontend | HTML, CSS, JavaScript |
| Image Processing | OpenCV, Pillow |
| AI Assistant | Ollama, Gemma 3 (1B) |

## Project Structure

```text
Explainable_Pneumonia_Detection/
├── backend/
│   ├── app.py
│   ├── assistant.py
│   ├── gradcam.py
│   ├── model_loader.py
│   └── predictor.py
├── frontend/
│   ├── index.html
│   ├── analyze.html
│   ├── explain.html
│   ├── insights.html
│   ├── assistant.html
│   └── style.css
├── models/
│   └── 3_CLASSES_PNEUMONIA.pth  # Add locally; not included in Git
├── static/
│   ├── uploads/
│   └── results/
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/jjk2006/Pneumo.ai.git
cd Pneumo.ai
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

For PyTorch, use the installation command appropriate for your system from the official PyTorch website:
https://pytorch.org/get-started/locally/

### 4. Add the trained model checkpoint

The trained checkpoint is not included in this repository.

Place your checkpoint at:

```text
models/3_CLASSES_PNEUMONIA.pth
```

The checkpoint must match the three-class EfficientNet-B0 architecture used by this project.

### 5. Set up the AI assistant

Install Ollama from:

https://ollama.com/

Pull the model:

```bash
ollama pull gemma3:1b
```

Make sure Ollama is running locally before using the assistant.

### 6. Run the application

From the project root:

```bash
python backend/app.py
```

Open the local address shown in your terminal, normally:

http://127.0.0.1:5000

## Explainable AI

Pneumo.AI uses Grad-CAM (Gradient-weighted Class Activation Mapping) to generate visual heatmaps that highlight image regions influencing the model's prediction.

These visualizations provide insight into model behavior but do not establish clinical evidence.

## Important Medical Disclaimer

Pneumo.AI is an educational and research prototype. It is not a medical device and has not been validated for clinical diagnosis.

Predictions and confidence scores must not be used as a substitute for professional medical advice, diagnosis, or treatment.

## Author

**Jibran Khot**

GitHub: https://github.com/jjk2006

---
If you find this project interesting, feel free to explore the repository.
