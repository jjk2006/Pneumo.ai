// =========================================================
// PNEUMO.AI ASSISTANT
// =========================================================

const chatMessages = document.getElementById("chatMessages");
const userInput = document.getElementById("userInput");
const sendButton = document.getElementById("sendButton");


// =========================================================
// CONVERSATION HISTORY
// =========================================================

let conversation = [];


// =========================================================
// ADD MESSAGE TO CHAT
// =========================================================

function addMessage(message, type) {

    const messageWrapper = document.createElement("div");

    messageWrapper.classList.add(
        "chat-message",
        type
    );

    const bubble = document.createElement("div");

    bubble.classList.add("message-bubble");

    bubble.textContent = message;

    messageWrapper.appendChild(bubble);

    chatMessages.appendChild(messageWrapper);

    chatMessages.scrollTop =
        chatMessages.scrollHeight;

}


// =========================================================
// SHOW TYPING INDICATOR
// =========================================================

function showTyping() {

    const typingWrapper =
        document.createElement("div");

    typingWrapper.classList.add(
        "chat-message",
        "assistant",
        "typing-message"
    );

    typingWrapper.id = "typingIndicator";

    const bubble =
        document.createElement("div");

    bubble.classList.add(
        "message-bubble",
        "typing-bubble"
    );

    bubble.textContent = "Thinking...";

    typingWrapper.appendChild(bubble);

    chatMessages.appendChild(
        typingWrapper
    );

    chatMessages.scrollTop =
        chatMessages.scrollHeight;
}


// =========================================================
// REMOVE TYPING INDICATOR
// =========================================================

function removeTyping() {

    const typing =
        document.getElementById(
            "typingIndicator"
        );

    if (typing) {

        typing.remove();

    }

}


// =========================================================
// SEND MESSAGE
// =========================================================

async function sendMessage() {

    const message =
        userInput.value.trim();


    // -----------------------------------------------------
    // EMPTY MESSAGE
    // -----------------------------------------------------

    if (!message) {

        return;

    }


    // -----------------------------------------------------
    // SHOW USER MESSAGE
    // -----------------------------------------------------

    addMessage(
        message,
        "user"
    );


    // -----------------------------------------------------
    // CLEAR INPUT
    // -----------------------------------------------------

    userInput.value = "";

    userInput.focus();


    // -----------------------------------------------------
    // SHOW TYPING
    // -----------------------------------------------------

    showTyping();


    // -----------------------------------------------------
    // SEND TO FLASK
    // -----------------------------------------------------

    try {

        const response =
            await fetch(
                "/assistant",
                {
                    method: "POST",

                    headers: {
                        "Content-Type":
                            "application/json"
                    },

                    body: JSON.stringify({

                        message: message,

                        conversation:
                            conversation

                    })
                }
            );


        const data =
            await response.json();


        // -------------------------------------------------
        // REMOVE TYPING
        // -------------------------------------------------

        removeTyping();


        // -------------------------------------------------
        // HANDLE ERROR
        // -------------------------------------------------

        if (!response.ok ||
            !data.success) {

            addMessage(
                data.error ||
                "Sorry, something went wrong.",
                "assistant"
            );

            return;

        }


        // -------------------------------------------------
        // AI ANSWER
        // -------------------------------------------------

        const answer =
            data.answer;


        addMessage(
            answer,
            "assistant"
        );


        // -------------------------------------------------
        // SAVE CONVERSATION
        // -------------------------------------------------

        conversation.push({

            role: "user",

            content: message

        });


        conversation.push({

            role: "assistant",

            content: answer

        });


        // -------------------------------------------------
        // KEEP ONLY RECENT HISTORY
        // -------------------------------------------------

        if (conversation.length > 6) {

            conversation =
                conversation.slice(-6);

        }


    } catch (error) {

        console.error(
            "Assistant error:",
            error
        );


        removeTyping();


        addMessage(
            "Unable to connect to the AI assistant. Please make sure Ollama is running.",
            "assistant"
        );

    }

}


// =========================================================
// SEND BUTTON
// =========================================================

sendButton.addEventListener(
    "click",
    sendMessage
);


// =========================================================
// ENTER KEY
// =========================================================

userInput.addEventListener(
    "keydown",
    function (event) {

        if (
            event.key === "Enter"
            &&
            !event.shiftKey
        ) {

            event.preventDefault();

            sendMessage();

        }

    }
);


// =========================================================
// SUGGESTED QUESTIONS
// =========================================================

document
    .querySelectorAll(".suggestion-btn")
    .forEach(
        function (button) {

            button.addEventListener(
                "click",
                function () {

                    userInput.value =
                        button.textContent.trim();

                    sendMessage();

                }
            );

        }
    );