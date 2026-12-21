from gradcam import generate_gradcam


IMAGE_PATH = r"C:\Users\jibran.LAPTOP-REFIMRHO\OneDrive\Desktop\PNEUMONIA_PROJECT\test_xray.jpg"

OUTPUT_PATH = r"static\results\gradcam_test.jpg"


result = generate_gradcam(
    IMAGE_PATH,
    OUTPUT_PATH
)


print("\n===== GRAD-CAM RESULT =====")
print("Prediction :", result["prediction"])
print(f"Confidence : {result['confidence'] * 100:.2f}%")

print("\nClass Probabilities:")
for class_name, probability in result["probabilities"].items():
    print(f"{class_name:10s}: {probability * 100:.2f}%")

print("\nGrad-CAM saved to:")
print(result["output_path"])