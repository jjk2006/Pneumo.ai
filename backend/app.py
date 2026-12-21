from flask import Flask, request, jsonify, send_from_directory
from werkzeug.utils import secure_filename

from assistant import ask_assistant
from predictor import predict_image
from gradcam import generate_gradcam

import os
import uuid


# =========================================================
# PATHS
# =========================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

FRONTEND_DIR = os.path.join(
    BASE_DIR,
    "frontend"
)

STATIC_FOLDER = os.path.join(
    BASE_DIR,
    "static"
)

UPLOAD_FOLDER = os.path.join(
    STATIC_FOLDER,
    "uploads"
)

RESULTS_FOLDER = os.path.join(
    STATIC_FOLDER,
    "results"
)


# =========================================================
# CREATE REQUIRED FOLDERS
# =========================================================

os.makedirs(
    STATIC_FOLDER,
    exist_ok=True
)

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)

os.makedirs(
    RESULTS_FOLDER,
    exist_ok=True
)


# =========================================================
# FLASK APP
# =========================================================

app = Flask(
    __name__,
    static_folder=None
)

app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024


# =========================================================
# ALLOWED IMAGE FORMATS
# =========================================================

ALLOWED_EXTENSIONS = {
    "jpg",
    "jpeg",
    "png",
    "webp"
}


def allowed_file(filename):

    return (
        "." in filename
        and
        filename.rsplit(".", 1)[1].lower()
        in ALLOWED_EXTENSIONS
    )


# =========================================================
# STATIC FILES
# =========================================================

@app.route("/static/<path:filename>")
def static_files(filename):

    return send_from_directory(
        STATIC_FOLDER,
        filename
    )


# =========================================================
# FRONTEND
# =========================================================

@app.route("/")
def home():

    return send_from_directory(
        FRONTEND_DIR,
        "index.html"
    )


@app.route("/<path:filename>")
def frontend(filename):

    return send_from_directory(
        FRONTEND_DIR,
        filename
    )


# =========================================================
# PREDICTION API
# =========================================================

@app.route("/predict", methods=["POST"])
def predict():

    # -----------------------------------------------------
    # CHECK FILE
    # -----------------------------------------------------

    if "image" not in request.files:

        return jsonify({
            "success": False,
            "error": "No image file was uploaded."
        }), 400

    file = request.files["image"]


    # -----------------------------------------------------
    # CHECK FILENAME
    # -----------------------------------------------------

    if file.filename == "":

        return jsonify({
            "success": False,
            "error": "No image was selected."
        }), 400


    # -----------------------------------------------------
    # CHECK EXTENSION
    # -----------------------------------------------------

    if not allowed_file(file.filename):

        return jsonify({
            "success": False,
            "error": (
                "Unsupported image format. "
                "Use JPG, JPEG, PNG or WEBP."
            )
        }), 400


    # -----------------------------------------------------
    # CREATE SAFE UNIQUE FILENAME
    # -----------------------------------------------------

    original_name = secure_filename(
        file.filename
    )

    extension = (
        original_name
        .rsplit(".", 1)[1]
        .lower()
    )

    unique_name = (
        f"{uuid.uuid4().hex}.{extension}"
    )


    # -----------------------------------------------------
    # IMAGE PATH
    # -----------------------------------------------------

    image_path = os.path.join(
        UPLOAD_FOLDER,
        unique_name
    )


    # -----------------------------------------------------
    # SAVE UPLOADED IMAGE
    # -----------------------------------------------------

    file.save(image_path)


    print("\n========================================")
    print("NEW IMAGE UPLOADED")
    print("Original :", original_name)
    print("Saved as :", unique_name)
    print("Path     :", image_path)
    print("========================================")


    try:

        # =================================================
        # RUN MODEL PREDICTION
        # =================================================

        result = predict_image(
            image_path
        )


        print(
            "Prediction :",
            result["prediction"]
        )

        print(
            "Confidence :",
            f'{result["confidence"] * 100:.2f}%'
        )


        # =================================================
        # GENERATE GRAD-CAM
        # =================================================

        gradcam_filename = (
            os.path.splitext(unique_name)[0]
            + "_gradcam.jpg"
        )

        gradcam_path = os.path.join(
            RESULTS_FOLDER,
            gradcam_filename
        )


        gradcam_result = generate_gradcam(
            image_path,
            gradcam_path
        )


        print(
            "Grad-CAM   :",
            gradcam_filename
        )

        print(
            "Grad-CAM path :",
            gradcam_path
        )

        print("========================================\n")


        # =================================================
        # RETURN COMPLETE RESULT
        # =================================================

        return jsonify({

            "success": True,

            "filename": unique_name,

            "original_filename": original_name,

            "prediction": result["prediction"],

            "confidence": result["confidence"],

            "probabilities": result["probabilities"],

            "gradcam_filename": gradcam_filename

        })


    except Exception as e:

        print("\n========================================")
        print("PREDICTION / GRAD-CAM ERROR")
        print(str(e))
        print("========================================\n")


        # -------------------------------------------------
        # REMOVE FAILED UPLOAD
        # -------------------------------------------------

        if os.path.exists(image_path):

            os.remove(image_path)


        return jsonify({

            "success": False,

            "error": str(e)

        }), 500


# =========================================================
# UPLOADED IMAGE
# =========================================================

@app.route("/uploads/<filename>")
def uploaded_image(filename):

    return send_from_directory(
        UPLOAD_FOLDER,
        filename
    )


# =========================================================
# AI ASSISTANT API
# =========================================================

@app.route("/assistant", methods=["POST"])
def assistant():

    try:

        # -------------------------------------------------
        # GET JSON DATA
        # -------------------------------------------------

        data = request.get_json()

        if not data:

            return jsonify({
                "success": False,
                "error": "No request data received."
            }), 400


        # -------------------------------------------------
        # GET USER MESSAGE
        # -------------------------------------------------

        user_message = data.get(
            "message",
            ""
        ).strip()


        # -------------------------------------------------
        # GET CONVERSATION HISTORY
        # -------------------------------------------------

        conversation = data.get(
            "conversation",
            []
        )


        # -------------------------------------------------
        # VALIDATE MESSAGE
        # -------------------------------------------------

        if not user_message:

            return jsonify({
                "success": False,
                "error": "Message cannot be empty."
            }), 400


        # -------------------------------------------------
        # ASK QWEN3
        # -------------------------------------------------

        answer = ask_assistant(
            user_message,
            conversation
        )


        # -------------------------------------------------
        # RETURN AI RESPONSE
        # -------------------------------------------------

        return jsonify({

            "success": True,

            "answer": answer

        })


    except Exception as e:

        print("\n========================================")
        print("ASSISTANT ENDPOINT ERROR")
        print(str(e))
        print("========================================\n")


        return jsonify({

            "success": False,

            "error": (
                "Unable to process assistant request."
            )

        }), 500


# =========================================================
# RUN SERVER
# =========================================================

if __name__ == "__main__":

    print("\n========================================")
    print("        PNEUMO.AI BACKEND")
    print("========================================")

    print(
        "Model API : "
        "http://127.0.0.1:5000/predict"
    )

    print(
        "Assistant : "
        "http://127.0.0.1:5000/assistant"
    )

    print(
        "Frontend  : "
        "http://127.0.0.1:5000/"
    )

    print(
        "Static    : "
        "http://127.0.0.1:5000/static/"
    )

    print("========================================\n")


    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )