document.addEventListener("DOMContentLoaded", () => {

    // =====================================================
    // GET STORED ANALYSIS RESULT
    // =====================================================

    const storedResult =
        localStorage.getItem("pneumoAIResult");

    if (!storedResult) {

        console.warn(
            "No analysis result found."
        );

        return;
    }


    let result;

    try {

        result = JSON.parse(
            storedResult
        );

    } catch (error) {

        console.error(
            "Invalid stored result:",
            error
        );

        return;
    }


    // =====================================================
    // GET RESULT DATA
    // =====================================================

    const prediction =
        result.prediction;

    const confidence =
        result.confidence * 100;

    const uploadedFilename =
        result.filename;

    const gradcamFilename =
        result.gradcam_filename;


    console.log(
        "===== EXPLAINABLE AI ====="
    );

    console.log(
        "Prediction:",
        prediction
    );

    console.log(
        "Confidence:",
        `${confidence.toFixed(2)}%`
    );

    console.log(
        "Original image:",
        uploadedFilename
    );

    console.log(
        "Grad-CAM:",
        gradcamFilename
    );


    // =====================================================
    // IMAGE ELEMENTS
    // =====================================================

    const imageElements =
        document.querySelectorAll(
            ".xai-image-wrapper img"
        );


    // First image = original X-ray
    if (
        imageElements.length >= 1 &&
        uploadedFilename
    ) {

        imageElements[0].src =
            `/static/uploads/${uploadedFilename}`;

        imageElements[0].alt =
            "Uploaded chest X-ray";
    }


    // Second image = Grad-CAM
    if (
        imageElements.length >= 2 &&
        gradcamFilename
    ) {

        imageElements[1].src =
            `/static/results/${gradcamFilename}`;

        imageElements[1].alt =
            "Grad-CAM explanation heatmap";
    }


    // =====================================================
    // PREDICTION SUMMARY
    // =====================================================

    const summaryItems =
        document.querySelectorAll(
            ".summary-item strong"
        );


    // MODEL PREDICTION
    if (summaryItems.length >= 1) {

        summaryItems[0].textContent =
            prediction;
    }


    // CONFIDENCE
    if (summaryItems.length >= 2) {

        summaryItems[1].textContent =
            `${confidence.toFixed(2)}%`;
    }


    // =====================================================
    // EXPLANATION TEXT
    // =====================================================

    const explanationParagraphs =
        document.querySelectorAll(
            ".explanation-main p"
        );


    if (
        explanationParagraphs.length >= 2
    ) {

        explanationParagraphs[1].innerHTML =
            `In this example, the explanation corresponds ` +
            `to the model's <strong>${prediction}</strong> prediction.`;
    }


    // =====================================================
    // PIPELINE PREDICTION
    // =====================================================

    const focusSteps =
        document.querySelectorAll(
            ".focus-step"
        );


    if (focusSteps.length >= 1) {

        const predictionText =
            focusSteps[0].querySelector("p");

        if (predictionText) {

            predictionText.textContent =
                `${prediction} · ${confidence.toFixed(2)}%`;
        }
    }


    // =====================================================
    // FINAL LOG
    // =====================================================

    console.log(
        "Explainable AI screen loaded successfully."
    );

});