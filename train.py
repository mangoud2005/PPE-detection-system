from ultralytics import YOLO

model=YOLO("yolov8n.pt")


model.train(
    data="dataset/PPEDATASET/data.yaml",
    epochs=3,
    imgsz=256,
    batch=2
)