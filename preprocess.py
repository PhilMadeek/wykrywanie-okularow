import cv2
import glob

def preprocess_folder(folder_pattern):
    files = glob.glob(folder_pattern)
    for path in files:
        img = cv2.imread(path)
        if img is None:
            continue
        
        # Poprawa kontrastu (CLAHE) w przestrzeni LAB
        lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
        l, a, b = cv2.split(lab)
        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
        cl = clahe.apply(l)
        enhanced = cv2.cvtColor(cv2.merge((cl, a, b)), cv2.COLOR_LAB2BGR)
        
        # Filtr bilateralny (odszumia, zachowując ostre krawędzie oprawek)
        final_img = cv2.bilateralFilter(enhanced, d=5, sigmaColor=50, sigmaSpace=50)
        cv2.imwrite(path, final_img)
    print(f"Przetworzono {len(files)} zdjęć w {folder_pattern}")

if __name__ == "__main__":
    preprocess_folder("dataset/train/images/*.jpg")
    preprocess_folder("dataset/valid/images/*.jpg")
    preprocess_folder("dataset/test/images/*.jpg")