# PPE Detection System

Training and inference scripts for detecting personal protective equipment (helmets, vests) on construction-site footage, using YOLOv8.

This is the training half of a project that was meant to ship with a live detector UI. The scripts here work; the application layer under `app/` is not written yet (see Status).

## What is here

| File | What it does |
| --- | --- |
| `train.py` | Fine-tunes `yolov8n.pt` on a local PPE dataset for 3 epochs at 256px, batch 2 |
| `test.py` | Runs the model on the webcam (`source=0`) and shows the annotated stream |

## Run it

```bash
pip install ultralytics
```

**Train** - the dataset is expected at `dataset/PPEDATASET/data.yaml` with the usual YOLO layout (`images/train`, `images/val`, `labels/...`):

```bash
python train.py
```

**Run on a webcam**:

```bash
python test.py
```

Press `q` in the preview window to stop.

## Status

- `train.py` and `test.py` are the whole working system today.
- `app/detector.py`, `app/tracker.py`, `app/main.py` and `app/ui.py` are empty files, kept as placeholders for a planned detector + tracker + interface. They do nothing yet.
- The dataset and the trained weights are git-ignored (`.gitignore`), so you have to supply your own dataset to train.

## Notes

- 3 epochs at 256px is a smoke test, not a trained model. Expect to raise `epochs` and `imgsz` for anything real.
- `reqiurments.txt` is an empty file with a typo in its name; the only dependency is `ultralytics`.
