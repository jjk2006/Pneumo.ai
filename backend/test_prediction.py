from predictor import predict_image


IMAGE_PATH = r"C:\Users\jibran.LAPTOP-REFIMRHO\OneDrive\Desktop\PNEUMONIA_PROJECT\test_xray.jpg"


result = predict_image(IMAGE_PATH)


print("\n===== PNEUMONIA PREDICTION =====")
print("Prediction :", result["prediction"])
print(f"Confidence : {result['confidence'] * 100:.2f}%")

print("\nClass Probabilities:")
for class_name, probability in result["probabilities"].items():
    print(f"{class_name:10s}: {probability * 100:.2f}%")