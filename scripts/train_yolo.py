#!/usr/bin/env python3
"""
Baseline Training and Evaluation Script for Stratified Mosquito Larvae Dataset (YOLO26)
Supports training and test-set evaluation using Ultralytics YOLO framework.

Authors: Apep Indra Saputra, Mu'awiyatu Al-Laitsi, Rohmadi, Syifa' As-Salafiyah, Prantiastio
Institution: Institut Teknologi Muhammadiyah Sumatera
Dataset DOI: 10.5281/zenodo.25603147
"""

import argparse
from ultralytics import YOLO


def train_and_evaluate(
    model_weights="yolo26n.pt",
    data_yaml="data.yaml",
    epochs=100,
    imgsz=640,
    batch=16,
    conf_thresh=0.25,
    project="runs/detect",
    name="mosquito_larvae_yolo26n",
):
    """Train YOLO model and evaluate on validation and test splits."""
    print("=" * 60)
    print(f"Initializing Model: {model_weights}")
    print(f"Dataset Config    : {data_yaml}")
    print("=" * 60)

    model = YOLO(model_weights)

    # Train model
    model.train(
        data=data_yaml,
        epochs=epochs,
        imgsz=imgsz,
        batch=batch,
        project=project,
        name=name,
        seed=42,
        deterministic=True,
    )

    # Evaluate on Test split
    print("\n" + "=" * 60)
    print("Evaluating Best Weights on Test Split...")
    print("=" * 60)
    metrics = model.val(
        data=data_yaml,
        split="test",
        imgsz=imgsz,
        conf=conf_thresh,
    )

    print(f"Test mAP@50    : {metrics.box.map50:.4f}")
    print(f"Test mAP@50-95 : {metrics.box.map:.4f}")
    print(f"Precision      : {metrics.box.mp:.4f}")
    print(f"Recall         : {metrics.box.mr:.4f}")
    print("=" * 60)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Train and evaluate YOLO26 baseline on Mosquito Larvae dataset."
    )
    parser.add_argument("--model", type=str, default="yolo26n.pt", help="Pretrained YOLO weights")
    parser.add_argument("--data", type=str, default="data.yaml", help="Path to data.yaml")
    parser.add_argument("--epochs", type=int, default=100, help="Number of training epochs")
    parser.add_argument("--imgsz", type=int, default=640, help="Input image resolution")
    parser.add_argument("--batch", type=int, default=16, help="Batch size")
    parser.add_argument("--conf", type=float, default=0.25, help="Optimal confidence threshold")

    args = parser.parse_args()
    train_and_evaluate(
        model_weights=args.model,
        data_yaml=args.data,
        epochs=args.epochs,
        imgsz=args.imgsz,
        batch=args.batch,
        conf_thresh=args.conf,
    )
