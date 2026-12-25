#!/usr/bin/env python3
"""
Quality Assurance (QA) Verification Script for Stratified Mosquito Larvae Dataset
Calculates:
1. One-to-One Greedy Mean Spatial IoU between Primary and Audit Annotators
2. Image-Level Object-Presence Consistency (Cohen's Kappa)
3. Dataset Integrity Check (Missing or Malformed YOLO Annotations)

Authors: Apep Indra Saputra, Mu'awiyatu Al-Laitsi, Rohmadi, Syifa' As-Salafiyah, Prantiastio
Institution: Institut Teknologi Muhammadiyah Sumatera
Dataset DOI: 10.5281/zenodo.25603147
"""

import os
import glob
import argparse
import numpy as np


def yolo_to_xyxy(box):
    """Convert normalized YOLO [x_center, y_center, width, height] to [x1, y1, x2, y2]."""
    xc, yc, w, h = box
    x1 = xc - (w / 2.0)
    y1 = yc - (h / 2.0)
    x2 = xc + (w / 2.0)
    y2 = yc + (h / 2.0)
    return [x1, y1, x2, y2]


def compute_iou(box_a, box_b):
    """Compute Intersection over Union (IoU) between two [x1, y1, x2, y2] bounding boxes."""
    xa1, ya1, xa2, ya2 = yolo_to_xyxy(box_a)
    xb1, yb1, xb2, yb2 = yolo_to_xyxy(box_b)

    inter_x1 = max(xa1, xb1)
    inter_y1 = max(ya1, yb1)
    inter_x2 = min(xa2, xb2)
    inter_y2 = min(ya2, yb2)

    inter_w = max(0.0, inter_x2 - inter_x1)
    inter_h = max(0.0, inter_y2 - inter_y1)
    inter_area = inter_w * inter_h

    area_a = max(0.0, xa2 - xa1) * max(0.0, ya2 - ya1)
    area_b = max(0.0, xb2 - xb1) * max(0.0, yb2 - yb1)
    union_area = area_a + area_b - inter_area

    if union_area <= 0.0:
        return 0.0
    return inter_area / union_area


def load_yolo_labels(label_path):
    """Load bounding boxes from a YOLO format .txt file."""
    boxes = []
    if not os.path.exists(label_path):
        return boxes
    with open(label_path, "r", encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) >= 5:
                coords = [float(x) for x in parts[1:5]]
                boxes.append(coords)
    return boxes


def greedy_iou_matching(boxes_primary, boxes_audit, iou_threshold=0.50):
    """
    Perform one-to-one greedy IoU matching between primary and audit annotations.
    Returns matched IoUs and count of unmatched/discrepant boxes.
    """
    if len(boxes_primary) == 0 and len(boxes_audit) == 0:
        return [], 0

    if len(boxes_primary) == 0 or len(boxes_audit) == 0:
        return [], abs(len(boxes_primary) - len(boxes_audit))

    iou_matrix = np.zeros((len(boxes_primary), len(boxes_audit)), dtype=np.float64)
    for i, b_p in enumerate(boxes_primary):
        for j, b_a in enumerate(boxes_audit):
            iou_matrix[i, j] = compute_iou(b_p, b_a)

    matched_ious = []
    used_primary = set()
    used_audit = set()

    candidates = []
    for i in range(len(boxes_primary)):
        for j in range(len(boxes_audit)):
            if iou_matrix[i, j] >= iou_threshold:
                candidates.append((iou_matrix[i, j], i, j))
    candidates.sort(key=lambda x: x[0], reverse=True)

    for iou_val, i, j in candidates:
        if i not in used_primary and j not in used_audit:
            used_primary.add(i)
            used_audit.add(j)
            matched_ious.append(iou_val)

    discrepancies = (len(boxes_primary) - len(used_primary)) + (len(boxes_audit) - len(used_audit))
    return matched_ious, discrepancies


def compute_cohens_kappa(y_primary, y_audit):
    """Compute Cohen's Kappa for binary image-level presence agreement."""
    assert len(y_primary) == len(y_audit), "Annotation lists must have equal length."
    n = len(y_primary)
    if n == 0:
        return 0.0

    tp = sum(1 for p, a in zip(y_primary, y_audit) if p == 1 and a == 1)
    tn = sum(1 for p, a in zip(y_primary, y_audit) if p == 0 and a == 0)
    fp = sum(1 for p, a in zip(y_primary, y_audit) if p == 1 and a == 0)
    fn = sum(1 for p, a in zip(y_primary, y_audit) if p == 0 and a == 1)

    po = (tp + tn) / n
    p_yes = ((tp + fp) / n) * ((tp + fn) / n)
    p_no = ((fn + tn) / n) * ((fp + tn) / n)
    pe = p_yes + p_no

    if pe == 1.0:
        return 1.0
    return (po - pe) / (1.0 - pe)


def run_qa_audit(primary_dir, audit_dir, iou_threshold=0.50):
    """Run full QA audit comparing primary labels against independent audit labels."""
    primary_files = sorted(glob.glob(os.path.join(primary_dir, "*.txt")))
    if not primary_files:
        print(f"[ERROR] No .txt label files found in: {primary_dir}")
        return

    all_matched_ious = []
    total_discrepancies = 0
    total_primary_boxes = 0
    total_audit_boxes = 0
    presence_primary = []
    presence_audit = []

    for p_path in primary_files:
        filename = os.path.basename(p_path)
        a_path = os.path.join(audit_dir, filename)

        boxes_p = load_yolo_labels(p_path)
        boxes_a = load_yolo_labels(a_path)

        total_primary_boxes += len(boxes_p)
        total_audit_boxes += len(boxes_a)

        presence_primary.append(1 if len(boxes_p) > 0 else 0)
        presence_audit.append(1 if len(boxes_a) > 0 else 0)

        matched_ious, discrepancies = greedy_iou_matching(boxes_p, boxes_a, iou_threshold)
        all_matched_ious.extend(matched_ious)
        total_discrepancies += discrepancies

    mean_iou = float(np.mean(all_matched_ious)) if all_matched_ious else 0.0
    std_iou = float(np.std(all_matched_ious)) if all_matched_ious else 0.0
    kappa = compute_cohens_kappa(presence_primary, presence_audit)

    print("=" * 62)
    print("MOSQUITO LARVAE DATASET - QUALITY ASSURANCE (QA) AUDIT REPORT")
    print("=" * 62)
    print(f"Audited Images                : {len(primary_files)}")
    print(f"Primary Annotator Boxes       : {total_primary_boxes}")
    print(f"Audit Annotator Boxes         : {total_audit_boxes}")
    print(f"Matched Box Pairs (IoU>={iou_threshold:.2f}) : {len(all_matched_ious)}")
    print(f"Discrepant Boxes (Adjudicated): {total_discrepancies}")
    print("-" * 62)
    print(f"Mean Spatial IoU              : {mean_iou:.4f} (SD: {std_iou:.4f}) [Target >= 0.70]")
    print(f"Cohen's Kappa (Presence)      : {kappa:.4f} [Target >= 0.80]")
    print("=" * 62)


def check_dataset_integrity(images_dir, labels_dir):
    """Verify 1-to-1 correspondence between images and YOLO label files."""
    valid_exts = (".jpg", ".jpeg", ".png", ".bmp", ".webp")
    image_files = [
        f for f in os.listdir(images_dir) if f.lower().endswith(valid_exts)
    ]

    missing_labels = []
    total_boxes = 0

    for img_file in image_files:
        stem = os.path.splitext(img_file)[0]
        lbl_path = os.path.join(labels_dir, f"{stem}.txt")
        if not os.path.exists(lbl_path):
            missing_labels.append(img_file)
        else:
            total_boxes += len(load_yolo_labels(lbl_path))

    print("\n" + "=" * 62)
    print("DATASET INTEGRITY VERIFICATION SUMMARY")
    print("=" * 62)
    print(f"Total Images Scanned          : {len(image_files)}")
    print(f"Total Verified Bounding Boxes : {total_boxes}")
    print(f"Missing Annotation Files      : {len(missing_labels)}")
    print("=" * 62)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Run QA Audit (Mean Spatial IoU & Cohen's Kappa) for YOLO Labels."
    )
    parser.add_argument(
        "--primary_dir",
        type=str,
        required=True,
        help="Path to primary annotator YOLO .txt labels directory",
    )
    parser.add_argument(
        "--audit_dir",
        type=str,
        required=True,
        help="Path to independent audit YOLO .txt labels directory",
    )
    parser.add_argument(
        "--images_dir",
        type=str,
        default=None,
        help="Optional path to images directory for integrity check",
    )
    parser.add_argument(
        "--iou_thresh",
        type=float,
        default=0.50,
        help="Minimum IoU threshold for box pairing (default: 0.50)",
    )

    args = parser.parse_args()
    run_qa_audit(args.primary_dir, args.audit_dir, args.iou_thresh)

    if args.images_dir:
        check_dataset_integrity(args.images_dir, args.primary_dir)
