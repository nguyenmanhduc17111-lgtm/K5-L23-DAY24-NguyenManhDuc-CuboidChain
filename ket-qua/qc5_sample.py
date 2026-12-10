"""Bốc mẫu QC 5 có seed từ bộ snapshot v1 (r2_L<n>_K2.csv) đã khóa.

Mẫu cuboid theo mục 8.5: ≥ 60 hộp duy nhất trong 50 m, ≥ 10 mỗi phần việc, ≥ 6 ở frame khó do
coach chỉ định, ≥ 1 Truck hoặc Bus nếu có, và có hộp ở dải trên 30 đến 50 m nếu phần việc có.
Mẫu quét frame: mỗi phần việc chọn trước các frame thưa hộp nhất (dễ sót E5).
Script chỉ điền cột nhận diện; người kiểm điền dung_sai, ma_loi, muc, rule_id và ghi chú.

python ket-qua/qc5_sample.py --seed <SEED> --hard s05f43,s02f15 --out-cuboid ket-qua/qc5.csv \
    --out-frames ket-qua/qc5-frames.csv
"""
import argparse
import csv
import math
import random
from pathlib import Path

CUBOID_FIELDS = "qc_id,lat,frame,box_id,class,dist_m,dung_sai,ma_loi,muc,rule_id,ambiguous_pending,ghi_chu".split(",")
FRAME_FIELDS = ("lat,frame,finding_id,trang_thai,class,dist_m,ma_loi,muc,rule_id,bang_chung,"
                "nguoi_kiem,nguoi_phan_xu,ghi_chu").split(",")
MAX_DIST = 50.0
FAR_BAND = 30.0


def load_parts(schedule, snapshots, prefix):
    parts = {}
    with schedule.open(newline="", encoding="utf-8-sig") as handle:
        for row in csv.DictReader(handle):
            parts[row["lat"]] = row["frames"].split()
    boxes = []
    for part in sorted(parts):
        path = snapshots / f"{prefix}_{part}_K2.csv"
        with path.open(newline="", encoding="utf-8-sig") as handle:
            for row in csv.DictReader(handle):
                dist = math.hypot(float(row["x"]), float(row["y"]))
                if dist <= MAX_DIST:
                    boxes.append(dict(lat=part, frame=row["frame"], box_id=row["id"],
                                      cls=row["class"], dist=dist))
    return parts, boxes


def sample(boxes, rng, total, per_part, hard_frames, hard_min):
    chosen = {}

    def take(pool, count, reason):
        pool = [b for b in pool if (b["frame"], b["box_id"]) not in chosen]
        for box in rng.sample(pool, min(count, len(pool))):
            chosen[(box["frame"], box["box_id"])] = dict(box, reason=reason)

    take([b for b in boxes if b["frame"] in hard_frames], hard_min, "frame_kho")
    for part in sorted({b["lat"] for b in boxes}):
        in_part = [b for b in boxes if b["lat"] == part]
        if not any(c["lat"] == part and c["dist"] > FAR_BAND for c in chosen.values()):
            take([b for b in in_part if b["dist"] > FAR_BAND], 1, "dai_30_50m")
        have = sum(1 for c in chosen.values() if c["lat"] == part)
        take(in_part, per_part - have, "han_ngach_phan_viec")
    if not any(c["cls"] in {"Truck", "Bus"} for c in chosen.values()):
        take([b for b in boxes if b["cls"] in {"Truck", "Bus"}], 1, "truck_bus")
    take(boxes, total - len(chosen), "bo_sung_ngau_nhien")
    return sorted(chosen.values(), key=lambda c: (c["lat"], c["frame"], int(c["box_id"])))


def pick_frames(parts, boxes, rng, per_part):
    picked = []
    for part, frames in sorted(parts.items()):
        counts = {f: sum(1 for b in boxes if b["frame"] == f) for f in frames}
        order = sorted(frames, key=lambda f: (counts[f], rng.random()))
        picked.extend((part, f, counts[f]) for f in order[:per_part])
    return picked


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, required=True)
    parser.add_argument("--hard", default="", help="frame khó do coach chỉ định, cách nhau bởi dấu phẩy")
    parser.add_argument("--snapshots", type=Path, default=Path("ket-qua/snapshots"))
    parser.add_argument("--schedule", type=Path, default=Path("ket-qua/schedule_r2.csv"))
    parser.add_argument("--prefix", default="r2", help="r2 cho bản v1; r1 chỉ để chạy thử")
    parser.add_argument("--total", type=int, default=60)
    parser.add_argument("--per-part", type=int, default=10)
    parser.add_argument("--hard-min", type=int, default=6)
    parser.add_argument("--frames-per-part", type=int, default=1)
    parser.add_argument("--out-cuboid", type=Path, required=True)
    parser.add_argument("--out-frames", type=Path, required=True)
    parser.add_argument("--force", action="store_true", help="cho phép ghi đè tệp đã có")
    args = parser.parse_args()

    for out in (args.out_cuboid, args.out_frames):
        if out.exists() and out.stat().st_size and not args.force:
            parser.error(f"{out} đã có dữ liệu; thêm --force nếu muốn ghi đè")
    hard = {f.strip() for f in args.hard.split(",") if f.strip()}
    parts, boxes = load_parts(args.schedule, args.snapshots, args.prefix)
    unknown = hard - {f for frames in parts.values() for f in frames}
    if unknown:
        parser.error(f"frame khó không thuộc lịch: {sorted(unknown)}")
    rng = random.Random(args.seed)
    chosen = sample(boxes, rng, args.total, args.per_part, hard, args.hard_min)
    frames = pick_frames(parts, boxes, rng, args.frames_per_part)

    with args.out_cuboid.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=CUBOID_FIELDS)
        writer.writeheader()
        for i, c in enumerate(chosen, 1):
            writer.writerow(dict(qc_id=f"Q{i:03d}", lat=c["lat"], frame=c["frame"], box_id=c["box_id"],
                                 **{"class": c["cls"]}, dist_m=f"{c['dist']:.1f}",
                                 ghi_chu=f"nhom_mau={c['reason']}"))
    with args.out_frames.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FRAME_FIELDS)
        writer.writeheader()
        for part, frame, count in frames:
            writer.writerow(dict(lat=part, frame=frame, trang_thai="chua_quet",
                                 ghi_chu=f"chon truoc: {count} hop trong 50 m (frame thua nhat)"))

    by_part = {p: sum(1 for c in chosen if c["lat"] == p) for p in sorted(parts)}
    print(f"seed={args.seed} prefix={args.prefix} hop_trong_50m={len(boxes)} mau={len(chosen)} "
          f"theo_phan_viec={by_part} frame_kho={sum(c['frame'] in hard for c in chosen)} "
          f"truck_bus={sum(c['cls'] in {'Truck', 'Bus'} for c in chosen)} "
          f"30_50m={sum(c['dist'] > FAR_BAND for c in chosen)} frame_quet={[f for _, f, _ in frames]}")


if __name__ == "__main__":
    main()
