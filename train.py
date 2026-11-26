import os
from ultralytics import YOLO

if __name__ == "__main__":
    model = YOLO("yolo11n.pt")
    data_path = os.path.abspath("dataset/data.yaml")
    
    model.train(
        data=data_path,
        epochs=25,
        imgsz=640,
        name="okulary_model"
    )