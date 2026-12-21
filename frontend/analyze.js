const xrayInput = document.getElementById("xrayInput");
const dropZone = document.getElementById("dropZone");

const filePreview = document.getElementById("filePreview");
const previewImage = document.getElementById("previewImage");

const fileName = document.getElementById("fileName");
const fileSize = document.getElementById("fileSize");

const removeFile = document.getElementById("removeFile");

const analyzeBtn = document.getElementById("analyzeBtn");
const readyText = document.getElementById("readyText");


/* =========================================================
   CURRENT FILE
   ========================================================= */

let currentFile = null;


/* =========================================================
   HANDLE FILE
   ========================================================= */

function handleFile(file) {

    if (!file) return;

    const validTypes = [
        "image/jpeg",
        "image/jpg",
        "image/png",
        "image/webp"
    ];

    if (!validTypes.includes(file.type)) {

        alert("Please select a JPG, JPEG, PNG, or WEBP image.");

        return;
    }


    currentFile = file;


    const reader = new FileReader();


    reader.onload = function(event) {

        previewImage.src = event.target.result;

        fileName.textContent = file.name;


        const sizeKB = file.size / 1024;


        fileSize.textContent =
            sizeKB < 1024
                ? `${sizeKB.toFixed(1)} KB`
                : `${(sizeKB / 1024).toFixed(2)} MB`;


        dropZone.style.display = "none";

        filePreview.classList.add("visible");

        analyzeBtn.disabled = false;

        readyText.textContent = "Image ready";

    };


    reader.readAsDataURL(file);
}


/* =========================================================
   FILE PICKER
   ========================================================= */

xrayInput.addEventListener("change", () => {

    const file = xrayInput.files[0];

    handleFile(file);

});


/* =========================================================
   DRAG OVER
   ========================================================= */

dropZone.addEventListener("dragover", (event) => {

    event.preventDefault();

    dropZone.classList.add("dragging");

});


/* =========================================================
   DRAG LEAVE
   ========================================================= */

dropZone.addEventListener("dragleave", () => {

    dropZone.classList.remove("dragging");

});


/* =========================================================
   DROP
   ========================================================= */

dropZone.addEventListener("drop", (event) => {

    event.preventDefault();

    dropZone.classList.remove("dragging");

    const file = event.dataTransfer.files[0];

    handleFile(file);

});


/* =========================================================
   REMOVE FILE
   ========================================================= */

removeFile.addEventListener("click", () => {

    currentFile = null;

    xrayInput.value = "";

    previewImage.src = "";

    filePreview.classList.remove("visible");

    dropZone.style.display = "flex";

    analyzeBtn.disabled = true;

    readyText.textContent = "Ready for an image";

});


/* =========================================================
   REAL MODEL ANALYSIS
   ========================================================= */

analyzeBtn.addEventListener("click", async () => {

    if (!currentFile) {

        alert("Please select an X-ray image first.");

        return;
    }


    /* Disable button during analysis */

    analyzeBtn.disabled = true;

    readyText.textContent = "Analyzing X-ray...";


    /* Create form data */

    const formData = new FormData();

    formData.append("image", currentFile);


    try {

        /* Send image to Flask */

        const response = await fetch("/predict", {

            method: "POST",

            body: formData

        });


        const result = await response.json();


        /* Handle backend error */

        if (!response.ok || !result.success) {

            throw new Error(
                result.error || "Prediction failed."
            );

        }


        console.log("===== MODEL RESULT =====");

        console.log("Prediction:", result.prediction);

        console.log(
            "Confidence:",
            (result.confidence * 100).toFixed(2) + "%"
        );

        console.log(
            "Probabilities:",
            result.probabilities
        );


        /*
         * Save result temporarily so results.html
         * can display it.
         */

        localStorage.setItem(
            "pneumoAIResult",
            JSON.stringify(result)
        );


        /* Go to Results screen */

        window.location.href = "results.html";


    } catch (error) {

        console.error("Prediction error:", error);


        alert(
            "Unable to analyze the X-ray.\n\n" +
            error.message
        );


        analyzeBtn.disabled = false;

        readyText.textContent = "Image ready";

    }

});