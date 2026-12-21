document.addEventListener("DOMContentLoaded", () => {

    const resultData = localStorage.getItem("pneumoAIResult");

    if (!resultData) {
        console.warn("No prediction result found.");
        return;
    }

    const result = JSON.parse(resultData);


    /* =====================================================
       ELEMENTS
       ===================================================== */

    const predictionClass =
        document.querySelector(".prediction-class");

    const predictionConfidence =
        document.querySelector(".prediction-confidence strong");

    const confidenceRingClass =
        document.querySelector(".ring-inner span");

    const confidenceRingValue =
        document.querySelector(".ring-inner strong");


    const probabilityRows =
        document.querySelectorAll(".probability-row");


    const image =
        document.querySelector(".result-image-wrapper img");


    const analysisId =
        document.querySelector(".result-time strong");


    /* =====================================================
       PREDICTION
       ===================================================== */

    const prediction = result.prediction;

    const confidence =
        result.confidence * 100;


    predictionClass.textContent = prediction;

    predictionConfidence.textContent =
        `${confidence.toFixed(2)}%`;

    confidenceRingClass.textContent =
        prediction;

    confidenceRingValue.textContent =
        `${Math.round(confidence)}%`;


    /* =====================================================
       ANALYSIS ID
       ===================================================== */

    const generatedId =
        "PX-" +
        Math.random()
            .toString(36)
            .substring(2, 7)
            .toUpperCase();

    analysisId.textContent = generatedId;


    /* =====================================================
       PROBABILITIES
       ===================================================== */

    const probabilities =
        result.probabilities;


    const classNames = [
        "NORMAL",
        "BACTERIAL",
        "VIRAL"
    ];


    probabilityRows.forEach((row) => {

        const classNameElement =
            row.querySelector(".probability-name");

        const valueElement =
            row.querySelector("strong");

        const fillElement =
            row.querySelector(".probability-fill");


        if (!classNameElement) return;


        /*
         * Get class name from the text inside
         * probability-name.
         */

        const className =
            classNameElement.textContent
                .trim()
                .toUpperCase();


        if (!classNames.includes(className)) return;


        const probability =
            (probabilities[className] || 0) * 100;


        /* Update percentage */

        valueElement.textContent =
            `${probability.toFixed(2)}%`;


        /* Update bar */

        fillElement.style.width =
            `${probability}%`;


        /* Highlight predicted class */

        if (className === prediction) {

            row.classList.add("selected");

        } else {

            row.classList.remove("selected");

        }

    });


    /* =====================================================
       UPLOADED IMAGE
       ===================================================== */

    if (result.filename) {

        image.src =
            `/static/uploads/${result.filename}`;

    }


    /* =====================================================
       SOFTMAX TOTAL
       ===================================================== */

    const probabilityFooter =
        document.querySelector(".probability-footer span:last-child");


    if (probabilityFooter) {

        const total =
            Object.values(probabilities)
                .reduce(
                    (sum, value) => sum + value,
                    0
                ) * 100;


        probabilityFooter.textContent =
            `Sum = ${total.toFixed(2)}%`;

    }


    /* =====================================================
       DEBUG
       ===================================================== */

    console.log("===== LIVE RESULTS =====");

    console.log("Prediction:", prediction);

    console.log(
        "Confidence:",
        `${confidence.toFixed(2)}%`
    );

    console.log(
        "Probabilities:",
        probabilities
    );

    console.log(
        "Uploaded image:",
        result.filename
    );

});