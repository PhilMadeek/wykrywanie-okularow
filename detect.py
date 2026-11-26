import cv2
from ultralytics import YOLO

def detect_glasses(image_path, output_path="wynik.jpg"):
    # Ten sam preprocessing przed detekcją
    img = cv2.imread(image_path)
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    cl = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8)).apply(l)
    enhanced = cv2.cvtColor(cv2.merge((cl, a, b)), cv2.COLOR_LAB2BGR)
    processed = cv2.bilateralFilter(enhanced, d=5, sigmaColor=50, sigmaSpace=50)

    # Predykcja wytrenowanym modelem
    model = YOLO("runs/detect/okulary_model/weights/best.pt")
    results = model(processed, conf=0.4)
    
    results[0].save(filename=output_path)
    if len(results[0].boxes) > 0:
        print(f"Wykryto okulary! Wynik zapisano jako {output_path}")
    else:
        print(f"Nie wykryto okularów. Zapisano jako {output_path}")

if __name__ == "__main__":
    detect_glasses("test.jpg")