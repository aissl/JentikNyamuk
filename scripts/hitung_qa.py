import os, re, sys, zipfile
from datetime import datetime
import numpy as np

def normalize_filename(fname):
    """Menghapus hash acak Roboflow (.rf.xxxx) dan ekstensi gambar agar nama file konsisten."""
    base = re.sub(r'\.rf\.[a-f0-9]+\.txt$', '', fname, flags=re.IGNORECASE)
    base = re.sub(r'_(jpg|jpeg|png|bmp|webp)$', '', base, flags=re.IGNORECASE)
    if base.lower().endswith('.txt'):
        base = base[:-4]
    return base

def yolo_to_xyxy(box):
    xc, yc, w, h = box
    return [xc - w/2.0, yc - h/2.0, xc + w/2.0, yc + h/2.0]

def compute_iou(box_a, box_b):
    xa1, ya1, xa2, ya2 = yolo_to_xyxy(box_a)
    xb1, yb1, xb2, yb2 = yolo_to_xyxy(box_b)
    iw = max(0.0, min(xa2, xb2) - max(xa1, xb1))
    ih = max(0.0, min(ya2, yb2) - max(ya1, yb1))
    inter = iw * ih
    union = max(0.0, xa2-xa1)*max(0.0, ya2-ya1) + max(0.0, xb2-xb1)*max(0.0, yb2-yb1) - inter
    return inter / union if union > 0.0 else 0.0

def parse_yolo_lines(lines):
    boxes = []
    for line in lines:
        p = line.strip().split()
        if len(p) >= 5:
            try:
                boxes.append([float(x) for x in p[1:5]])
            except ValueError:
                continue
    return boxes

def load_labels_from_source(source_path):
    """Membaca semua file label .txt baik dari file .zip maupun folder biasa."""
    labels_dict = {}
    ignore_files = {"classes.txt", "obj.names", "train.txt", "valid.txt", "test.txt"}

    if os.path.isfile(source_path) and source_path.lower().endswith(".zip"):
        with zipfile.ZipFile(source_path, "r") as zf:
            for member in zf.namelist():
                if member.endswith("/") or "__MACOSX" in member:
                    continue
                fname = os.path.basename(member)
                if fname.lower().endswith(".txt") and fname.lower() not in ignore_files:
                    norm_name = normalize_filename(fname)
                    content = zf.read(member).decode("utf-8", errors="ignore").splitlines()
                    labels_dict[norm_name] = parse_yolo_lines(content)
    elif os.path.isdir(source_path):
        for root, _, files in os.walk(source_path):
            for fname in files:
                if fname.lower().endswith(".txt") and fname.lower() not in ignore_files:
                    norm_name = normalize_filename(fname)
                    full_p = os.path.join(root, fname)
                    with open(full_p, "r", encoding="utf-8", errors="ignore") as f:
                        labels_dict[norm_name] = parse_yolo_lines(f.readlines())
    return labels_dict

def greedy_iou_matching(bp, ba, thresh=0.50):
    if not bp and not ba: return [], 0
    if not bp or not ba: return [], abs(len(bp) - len(ba))
    cands = []
    for i, a in enumerate(bp):
        for j, b in enumerate(ba):
            iou = compute_iou(a, b)
            if iou >= thresh:
                cands.append((iou, i, j))
    cands.sort(key=lambda x: x[0], reverse=True)
    matched, up, ua = [], set(), set()
    for iou, i, j in cands:
        if i not in up and j not in ua:
            up.add(i); ua.add(j); matched.append(iou)
    return matched, (len(bp)-len(up)) + (len(ba)-len(ua))

def compute_kappa(yp, ya):
    n = len(yp)
    if n == 0: return 0.0
    tp = sum(1 for p, a in zip(yp, ya) if p==1 and a==1)
    tn = sum(1 for p, a in zip(yp, ya) if p==0 and a==0)
    fp = sum(1 for p, a in zip(yp, ya) if p==1 and a==0)
    fn = sum(1 for p, a in zip(yp, ya) if p==0 and a==1)
    po = (tp + tn) / n
    pe = ((tp+fp)/n)*((tp+fn)/n) + ((fn+tn)/n)*((fp+tn)/n)
    return 1.0 if pe == 1.0 else (po - pe) / (1.0 - pe)

def main():
    base = os.path.dirname(os.path.abspath(__file__))
    os.chdir(base)

    p_src = "Anonator1.zip" if os.path.exists("Anonator1.zip") else input("Path file/folder Anonator1: ").strip().strip('"')
    a_src = "Anonator2.zip" if os.path.exists("Anonator2.zip") else input("Path file/folder Anonator2: ").strip().strip('"')

    if not os.path.exists(p_src):
        print(f"[ERROR] File/folder tidak ditemukan: {p_src}"); return
    if not os.path.exists(a_src):
        print(f"[ERROR] File/folder tidak ditemukan: {a_src}"); return

    dict_p = load_labels_from_source(p_src)
    dict_a = load_labels_from_source(a_src)

    if not dict_p:
        print(f"[ERROR] Tidak ada file anotasi .txt di dalam {p_src}"); return

    all_files = sorted(set(dict_p.keys()) | set(dict_a.keys()))
    ious, disc, tp_box, ta_box, pp, pa, bad = [], 0, 0, 0, [], [], []

    for fn in all_files:
        bp = dict_p.get(fn, [])
        ba = dict_a.get(fn, [])
        tp_box += len(bp)
        ta_box += len(ba)
        pp.append(1 if bp else 0)
        pa.append(1 if ba else 0)
        m, d = greedy_iou_matching(bp, ba, 0.50)
        ious.extend(m)
        disc += d
        if d > 0:
            bad.append(f"  - {fn} (Anonator1: {len(bp)}, Anonator2: {len(ba)}, Selisih: {d})")

    miou = float(np.mean(ious)) if ious else 0.0
    siou = float(np.std(ious)) if ious else 0.0
    kap = compute_kappa(pp, pa)

    rep = [
        "="*64,
        "MOSQUITO LARVAE DATASET - QUALITY ASSURANCE (QA) AUDIT REPORT",
        "="*64,
        f"Timestamp                     : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        f"Primary Source                : {os.path.abspath(p_src)}",
        f"Audit Source                  : {os.path.abspath(a_src)}",
        "-"*64,
        f"Audited Images                : {len(all_files)}",
        f"Anonator1 Boxes (Primary)     : {tp_box}",
        f"Anonator2 Boxes (Audit)       : {ta_box}",
        f"Matched Box Pairs (IoU>=0.50) : {len(ious)}",
        f"Discrepant Boxes (Adjudicated): {disc}",
        "-"*64,
        f"Mean Spatial IoU              : {miou:.4f} (SD: {siou:.4f}) [Target >= 0.70]",
        f"Cohen's Kappa (Presence)      : {kap:.4f} [Target >= 0.80]",
        "="*64
    ]
    if bad:
        rep.append("\nDAFTAR FILE DENGAN SELISIH KOTAK (PERLU ADJUDIKASI):")
        rep.extend(bad)
        rep.append("="*64)

    text = "\n".join(rep)
    print("\n" + text)
    out = os.path.join(base, "qa_audit_report.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"\n[SUKSES] Laporan lengkap berhasil disimpan ke:\n{out}")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n[ERROR]: {e}")
    input("\nTekan ENTER untuk keluar...")
