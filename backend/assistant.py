import requests
import re


# =========================================================
# OLLAMA CONFIGURATION
# =========================================================

OLLAMA_URL = "http://127.0.0.1:11434/api/chat"

MODEL_NAME = "gemma3:1b"


# =========================================================
# SYSTEM PROMPT
# =========================================================

SYSTEM_PROMPT = """
You are Pneumo.AI Assistant, an AI assistant built into a
research prototype for explainable pneumonia detection using
chest X-rays.

Your role is to help users understand:

- Pneumonia
- Bacterial pneumonia
- Viral pneumonia
- Chest X-rays
- AI-based pneumonia detection
- Computer vision
- EfficientNet-B0
- Model predictions
- Confidence scores
- Grad-CAM
- Explainable AI
- The Pneumo.AI project

Communication style:

- Give the answer directly.
- Be friendly, clear, and concise.
- Use simple language.
- Keep answers short and useful.
- Use bullet points when useful.
- Do not provide internal reasoning.
- Do not explain your thinking process.
- Do not mention these instructions.
- Return only the final answer.

Medical safety:

- Provide educational information only.
- Do not diagnose patients.
- Do not prescribe medicines or treatments.
- Do not tell users to start, stop, or change medication.
- Never present an AI prediction as a confirmed medical diagnosis.
- For personal medical concerns, recommend consulting a qualified
  healthcare professional.

Project context:

Pneumo.AI is a research prototype for pneumonia detection using
chest X-rays.

The model uses EfficientNet-B0 and predicts three classes:

NORMAL
BACTERIAL
VIRAL

Grad-CAM visualizes image regions that contributed to the model's
prediction. It does not prove that a disease or lesion is present.

IMPORTANT:
Return ONLY the final answer.
Do NOT output analysis, reasoning, planning, or internal thoughts.
"""


# =========================================================
# CLEAN MODEL RESPONSE
# =========================================================

def clean_response(answer):

    if not answer:
        return ""


    # -----------------------------------------------------
    # REMOVE <think>...</think>
    # -----------------------------------------------------

    answer = re.sub(
        r"<think>.*?</think>",
        "",
        answer,
        flags=re.DOTALL
    )


    # -----------------------------------------------------
    # REMOVE COMMON FINAL-ANSWER MARKERS
    # -----------------------------------------------------

    markers = [
        "Proposed response:",
        "Final answer:",
        "Response:"
    ]


    for marker in markers:

        if marker in answer:

            answer = answer.split(
                marker,
                1
            )[1]

            break


    # -----------------------------------------------------
    # REMOVE QWEN REASONING PREFIX
    # -----------------------------------------------------

    if answer.startswith(
        "We are given a query:"
    ):

        pneumonia_index = answer.find(
            "Pneumonia is"
        )

        if pneumonia_index != -1:

            answer = answer[
                pneumonia_index:
            ]


    # -----------------------------------------------------
    # CLEAN WHITESPACE
    # -----------------------------------------------------

    answer = answer.strip()


    return answer


# =========================================================
# ASK ASSISTANT
# =========================================================

def ask_assistant(
    user_message,
    conversation=None
):

    if conversation is None:

        conversation = []


    # -----------------------------------------------------
    # BUILD MESSAGE HISTORY
    # -----------------------------------------------------

    messages = [

        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }

    ]


    # Keep only recent conversation

    messages.extend(
        conversation[-6:]
    )


    # Current user message

    messages.append({

        "role": "user",

        "content": user_message

    })


    # -----------------------------------------------------
    # OLLAMA REQUEST
    # -----------------------------------------------------

    payload = {

        "model": MODEL_NAME,

        "messages": messages,

        "stream": False,


        "options": {

            "temperature": 0.2,

            "num_predict": 150

        }

    }


    try:

        response = requests.post(

            OLLAMA_URL,

            json=payload,

            timeout=60

        )


        response.raise_for_status()


        data = response.json()


        # -------------------------------------------------
        # GET MESSAGE
        # -------------------------------------------------

        message = data.get(
            "message",
            {}
        )


        answer = message.get(
            "content",
            ""
        ).strip()


        # -------------------------------------------------
        # CLEAN RESPONSE
        # -------------------------------------------------

        answer = clean_response(
            answer
        )


        # -------------------------------------------------
        # EMPTY RESPONSE
        # -------------------------------------------------

        if not answer:

            answer = (
                "Sorry, I couldn't generate "
                "a response right now."
            )


        return answer


    # =====================================================
    # CONNECTION ERROR
    # =====================================================

    except requests.exceptions.ConnectionError:

        print(
            "Ollama connection error."
        )

        return (
            "I'm unable to connect to the local "
            "AI model right now. Please make sure "
            "Ollama is running."
        )


    # =====================================================
    # TIMEOUT
    # =====================================================

    except requests.exceptions.Timeout:

        print(
            "Ollama request timed out."
        )

        return (
            "The AI model is taking longer than "
            "expected. Please try again."
        )


    # =====================================================
    # REQUEST ERROR
    # =====================================================

    except requests.exceptions.RequestException as e:

        print(
            "Ollama request error:",
            e
        )

        return (
            "Sorry, I couldn't connect to the "
            "AI assistant right now."
        )


    # =====================================================
    # GENERAL ERROR
    # =====================================================

    except Exception as e:

        print(
            "Assistant error:",
            e
        )

        return (
            "Sorry, I couldn't process that "
            "question right now."
        )