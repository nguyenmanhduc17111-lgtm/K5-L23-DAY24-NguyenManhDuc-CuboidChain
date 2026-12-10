"""Flag cuboids for review using a local VF point cloud and a snapshot CSV.

Nhóm DAY24 · bản nháp từ checks_starter.py. 3 luật mẫu (R_DAY, R_SIZE, R_PTS) + 6 luật của nhóm:
  R_HUONG    E1  trục hộp lệch > 30° so với trục chính của cụm điểm (lệch hướng)
  R_NGUOCDAU E1  hộp chạy ngược chiều ≥ 2 xe cùng làn (nghi ngược đầu)
  R_TRUNG    E6  hai hộp chồng nhau BEV-IoU > 0,3: cờ hộp ít điểm hơn (hộp trùng)
  R_TREN     E6  nhiều điểm ngay phía trên nóc hộp (tán cây, tường, nhà): nghi hộp ma
  R_LOP      E4  kích thước ngoài dải lớp đang gán nhưng khớp dải của lớp khác
  R_HUT      E7/E3  nhiều điểm vật thể tràn ra ngoài hộp: lệch một phía → E7, tràn hai phía → E3
Mọi cờ chỉ là gợi ý để người kiểm mở lại; đối chiếu camera và view Side trước khi ghi lỗi.
Các ngưỡng nằm ở khối THAM SỐ để chỉnh sau khi đo recall/precision bằng scripts/script_eval.py.

Cấu hình (PROFILE):
  don_a  (mặc định, Vòng 2, ĐX-04 / Đơn A): chỉ xét hộp trong 30 m; R_SIZE và R_LOP dùng dải
         Bảng 4.3 nới ±5% cho Car, Truck, Bus và ±10% cho Pedestrian, Cyclist.
  vong1  (Vòng 1, commit ecf1e69): hộp trong 50 m, dải Bảng 4.3 nới ±15% cho mọi lớp.
Chọn bằng --profile hoặc biến môi trường CHECKS_PROFILE (script_eval.py nạp module nên dùng biến
môi trường), ví dụ PowerShell: $env:CHECKS_PROFILE = "vong1".
"""

import argparse
import csv
import json
import math
import os
from pathlib import Path
import re
import sys

import numpy as np

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
VEHICLES = {"Car", "Truck", "Bus"}
ROAD_USERS = VEHICLES | {"Cyclist"}

# ---- THAM SỐ (chỉnh sau khi đo) -------------------------------------------------------------
GROUND_CLEARANCE = 0.3     # điểm cao hơn mặt đường bao nhiêu mét thì tính là điểm của vật
HUONG_MIN_POINTS = 30      # R_HUONG: số điểm vật tối thiểu để tin trục chính
HUONG_MIN_ELONGATION = 3.0  # R_HUONG: tỷ lệ phương sai trục dài / trục ngắn tối thiểu
HUONG_MAX_DEG = 30.0       # R_HUONG: lệch trục lớn hơn mức này thì cờ (khớp ngưỡng E1 mức chính)
NGUOC_RADIUS = 25.0        # R_NGUOCDAU: bán kính tìm xe cùng làn (m)
NGUOC_LANE_HALF = 1.5      # R_NGUOCDAU: lệch ngang tối đa để coi là cùng làn (m)
NGUOC_PARALLEL_DEG = 20.0  # R_NGUOCDAU: hai trục coi là song song nếu lệch dưới mức này
NGUOC_MIN_VOTES = 2        # R_NGUOCDAU: số xe cùng làn chạy ngược chiều tối thiểu
TRUNG_IOU = 0.3            # R_TRUNG: BEV-IoU tối thiểu để coi là hộp trùng
TREN_BAND = (0.3, 4.0)     # R_TREN: dải chiều cao phía trên nóc hộp để đếm điểm (m)
TREN_MIN_POINTS = 30       # R_TREN: số điểm phía trên tối thiểu
TREN_RATIO = 1.0           # R_TREN: điểm phía trên ≥ tỷ lệ này × điểm trong hộp
HUT_MARGIN = 0.5           # R_HUT: bề dày lớp vỏ quanh hộp để tìm điểm tràn ra (m)
HUT_MIN_POINTS = 15        # R_HUT: số điểm tràn tối thiểu
HUT_RATIO = 0.25           # R_HUT: điểm tràn ≥ tỷ lệ này × điểm vật trong hộp
HUT_TWO_SIDED = 0.3        # R_HUT: mỗi phía có ≥ tỷ lệ này số điểm tràn thì coi là tràn hai phía (E3)

# Cấu hình theo vòng: phạm vi xét (m) và dung sai nới dải kích thước Bảng 4.3 theo lớp.
PROFILES = {
    "don_a": {"max_dist": 30.0,
              "size_tol": {"Car": 0.05, "Truck": 0.05, "Bus": 0.05, "Pedestrian": 0.10, "Cyclist": 0.10}},
    "vong1": {"max_dist": 50.0,
              "size_tol": {cls: 0.15 for cls in ("Car", "Truck", "Bus", "Pedestrian", "Cyclist")}},
}
PROFILE = MAX_DIST = SIZE_TOL = None


def apply_profile(name):
    global PROFILE, MAX_DIST, SIZE_TOL
    if name not in PROFILES:
        raise ValueError(f"PROFILE không hợp lệ: {name} (chọn {', '.join(PROFILES)})")
    PROFILE, MAX_DIST, SIZE_TOL = name, PROFILES[name]["max_dist"], PROFILES[name]["size_tol"]


apply_profile(os.environ.get("CHECKS_PROFILE", "don_a"))
# -----------------------------------------------------------------------------------------------


class Context:
    def __init__(self, points, boxes):
        self.points = points
        self.boxes = boxes
        self._cache = {}

    def _cached(self, key, compute):
        if key not in self._cache:
            self._cache[key] = compute()
        return self._cache[key]

    def local(self, box, points=None):
        """Signed coordinates of points in the box frame: u along +x (front), v to the left."""
        pts = self.points if points is None else points
        dx = pts[:, 0] - box["x"]
        dy = pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return c * dx + s * dy, -s * dx + c * dy

    def footprint(self, box):
        u, v = self.local(box)
        return abs(u), abs(v)

    def in_box_mask(self, box, margin=0.0, z_low=None, z_high=None):
        u, v = self.footprint(box)
        z = self.points[:, 2]
        low = box["z"] - box["h"] / 2 - margin if z_low is None else z_low
        high = box["z"] + box["h"] / 2 + margin if z_high is None else z_high
        return (u <= box["l"] / 2 + margin) & (v <= box["w"] / 2 + margin) & (z >= low) & (z <= high)

    def points_in_box(self, box):
        return self._cached(("pts", box["frame"], box["id"]),
                            lambda: self.points[self.in_box_mask(box)])

    def ground_z(self, box):
        def compute():
            u, v = self.footprint(box)
            l, w = box["l"] / 2, box["w"] / 2
            z = self.points[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
            if len(z) < 12:
                return None
            ground = float(np.percentile(z, 5))
            if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
                return None
            return ground
        return self._cached(("ground", box["frame"], box["id"]), compute)

    def object_floor(self, box):
        """Height above which a point counts as part of an object, not the road."""
        ground = self.ground_z(box)
        base = ground if ground is not None else box["z"] - box["h"] / 2
        return base + GROUND_CLEARANCE

    def size_range(self, cls):
        tol = SIZE_TOL[cls]
        return tuple((low * (1 - tol), high * (1 + tol)) for low, high in SIZES[cls])

    def neighbors(self, box, radius):
        return [other for other in self.boxes if other["id"] != box["id"]
                and math.hypot(other["x"] - box["x"], other["y"] - box["y"]) <= radius]

    def other_boxes_mask(self, box, radius=10.0):
        """Points that belong to any neighbouring box, so they are not counted for this one."""
        mask = np.zeros(len(self.points), dtype=bool)
        for other in self.neighbors(box, radius):
            mask |= self.in_box_mask(other)
        return mask


def corners(box):
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    half = [(box["l"] / 2, box["w"] / 2), (-box["l"] / 2, box["w"] / 2),
            (-box["l"] / 2, -box["w"] / 2), (box["l"] / 2, -box["w"] / 2)]
    return [(box["x"] + c * u - s * v, box["y"] + s * u + c * v) for u, v in half]


def polygon_area(poly):
    return 0.5 * abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1])))


def clip_polygon(subject, clipper):
    """Sutherland–Hodgman clipping of a convex polygon by a counter-clockwise convex clipper."""
    def inside(p, a, b):
        return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]) >= 0

    def intersect(p, q, a, b):
        dx1, dy1 = q[0] - p[0], q[1] - p[1]
        dx2, dy2 = b[0] - a[0], b[1] - a[1]
        den = dx1 * dy2 - dy1 * dx2
        if abs(den) < 1e-12:
            return q
        t = ((a[0] - p[0]) * dy2 - (a[1] - p[1]) * dx2) / den
        return p[0] + t * dx1, p[1] + t * dy1

    output = subject
    for a, b in zip(clipper, clipper[1:] + clipper[:1]):
        if not output:
            break
        current, output = output, []
        for p, q in zip(current, current[1:] + current[:1]):
            if inside(q, a, b):
                if not inside(p, a, b):
                    output.append(intersect(p, q, a, b))
                output.append(q)
            elif inside(p, a, b):
                output.append(intersect(p, q, a, b))
    return output


def bev_iou(a, b):
    inter = clip_polygon(corners(a), corners(b))
    area = polygon_area(inter) if len(inter) >= 3 else 0.0
    union = a["l"] * a["w"] + b["l"] * b["w"] - area
    return area / union if union > 0 else 0.0


def axis_diff_deg(a, b):
    """Angle between two undirected axes, 0–90°."""
    d = abs(a - b) % math.pi
    return math.degrees(min(d, math.pi - d))


def heading_diff_deg(a, b):
    """Angle between two directed headings, 0–180°."""
    d = abs(a - b) % math.tau
    return math.degrees(min(d, math.tau - d))


# ---- Luật mẫu (starter) ------------------------------------------------------------------------

def rule_day(box, ctx):
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2
    return ["E2"] if ground is not None and abs(bottom - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = ctx.size_range(box["cls"])
    return ["E3"] if any(not low <= box[axis] <= high
                          for axis, (low, high) in zip(("l", "w", "h"), bounds)) else []


def rule_pts(box, ctx):
    # Few points are a reason to inspect E6, including when a real object is occluded.
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


# ---- Luật của nhóm -----------------------------------------------------------------------------

def rule_huong(box, ctx):
    """E1 lệch hướng: trục dài của hộp lệch quá 30° so với trục chính của cụm điểm vật."""
    if box["cls"] not in VEHICLES:
        return []
    z = ctx.points[:, 2]
    near = (np.hypot(ctx.points[:, 0] - box["x"], ctx.points[:, 1] - box["y"]) <= box["l"] / 2)
    mask = near & (z >= ctx.object_floor(box)) & (z <= box["z"] + box["h"] / 2 + 0.3)
    mask &= ~ctx.other_boxes_mask(box)
    xy = ctx.points[mask][:, :2]
    if len(xy) < HUONG_MIN_POINTS:
        return []
    eigval, eigvec = np.linalg.eigh(np.cov((xy - xy.mean(axis=0)).T))
    if eigval[0] <= 0 or eigval[1] / eigval[0] < HUONG_MIN_ELONGATION:
        return []
    axis = math.atan2(eigvec[1, 1], eigvec[0, 1])
    return ["E1"] if axis_diff_deg(axis, box["yaw"]) > HUONG_MAX_DEG else []


def rule_nguocdau(box, ctx):
    """E1 ngược đầu: hộp song song nhưng chạy ngược chiều với ≥ 2 xe cùng làn, không xe nào cùng chiều."""
    if box["cls"] not in ROAD_USERS:
        return []
    opposite = same = 0
    for other in ctx.neighbors(box, NGUOC_RADIUS):
        if other["cls"] not in ROAD_USERS:
            continue
        if axis_diff_deg(other["yaw"], box["yaw"]) > NGUOC_PARALLEL_DEG:
            continue
        # Lateral offset of this box from the other box's centre line.
        c, s = math.cos(other["yaw"]), math.sin(other["yaw"])
        lateral = -s * (box["x"] - other["x"]) + c * (box["y"] - other["y"])
        if abs(lateral) > NGUOC_LANE_HALF:
            continue
        if heading_diff_deg(other["yaw"], box["yaw"]) > 90:
            opposite += 1
        else:
            same += 1
    return ["E1"] if opposite >= NGUOC_MIN_VOTES and same == 0 else []


def rule_trung(box, ctx):
    """E6 hộp trùng: chồng lên hộp khác quá 0,3 BEV-IoU; chỉ cờ hộp ít điểm hơn (hòa: ID lớn hơn)."""
    mine = len(ctx.points_in_box(box))
    for other in ctx.neighbors(box, (box["l"] + other_max_len(ctx)) / 2):
        if bev_iou(box, other) <= TRUNG_IOU:
            continue
        theirs = len(ctx.points_in_box(other))
        if mine < theirs or (mine == theirs and str(box["id"]) > str(other["id"])):
            return ["E6"]
    return []


def other_max_len(ctx):
    return ctx._cached(("max_len",), lambda: max((b["l"] for b in ctx.boxes), default=0.0))


def rule_tren(box, ctx):
    """E6 nghi hộp ma: phía trên nóc hộp có nhiều điểm hơn bên trong (tán cây, tường, mái nhà)."""
    top = box["z"] + box["h"] / 2
    above = ctx.in_box_mask(box, z_low=top + TREN_BAND[0], z_high=top + TREN_BAND[1])
    n_above = int(np.count_nonzero(above))
    n_in = len(ctx.points_in_box(box))
    return ["E6"] if n_above >= TREN_MIN_POINTS and n_above >= TREN_RATIO * n_in else []


def rule_lop(box, ctx):
    """E4 nghi sai lớp: ngoài dải kích thước của lớp đang gán nhưng nằm gọn trong dải của lớp khác."""
    def fits(cls):
        return all(low <= box[axis] <= high
                   for axis, (low, high) in zip(("l", "w", "h"), ctx.size_range(cls)))
    if fits(box["cls"]):
        return []
    return ["E4"] if any(fits(cls) for cls in SIZES if cls != box["cls"]) else []


def rule_hut(box, ctx):
    """E7/E3: điểm của vật tràn ra lớp vỏ 0,5 m quanh hộp. Tràn một phía → E7, hai phía → E3."""
    floor = ctx.object_floor(box)
    top = box["z"] + box["h"] / 2
    inside = ctx.in_box_mask(box, z_low=floor, z_high=top)
    n_inside = int(np.count_nonzero(inside))
    if n_inside == 0:
        return []
    shell = ctx.in_box_mask(box, margin=HUT_MARGIN, z_low=floor, z_high=top + 0.3) & ~inside
    shell &= ~ctx.other_boxes_mask(box)
    n_shell = int(np.count_nonzero(shell))
    if n_shell < HUT_MIN_POINTS or n_shell < HUT_RATIO * n_inside:
        return []
    u, v = ctx.local(box, ctx.points[shell])
    front, back = np.count_nonzero(u > box["l"] / 2), np.count_nonzero(u < -box["l"] / 2)
    left, right = np.count_nonzero(v > box["w"] / 2), np.count_nonzero(v < -box["w"] / 2)
    two_sided = (min(front, back) >= HUT_TWO_SIDED * n_shell
                 or min(left, right) >= HUT_TWO_SIDED * n_shell)
    return ["E3"] if two_sided else ["E7"]


# ---- Phần chạy (giữ nguyên từ starter) ---------------------------------------------------------

def load_snapshot(path):
    boxes = {}
    seen = set()
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not set(FIELDS) <= set(reader.fieldnames or ()):
            raise ValueError(f"{path}: thiếu cột snapshot")
        for row in reader:
            f, ident = row["frame"], row["id"]
            key = f, ident
            box = {k: float(row[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")}
            if (key in seen or not ident or row["class"] not in SIZES
                    or not all(map(math.isfinite, box.values()))
                    or min(box["l"], box["w"], box["h"]) <= 0
                    or row["occluded"] not in {"0", "1"}):
                raise ValueError(f"{path}:{reader.line_num}: hộp không hợp lệ hoặc trùng ID")
            seen.add(key)
            if math.hypot(box["x"], box["y"]) <= MAX_DIST:
                boxes.setdefault(f, []).append(dict(box, frame=f, id=ident, cls=row["class"],
                                                    occluded=row["occluded"] == "1"))
    return boxes


def load_points(data_dir, frame):
    match = re.fullmatch(r"s(\d{2})f(\d{2})", frame)
    if match is None:
        raise ValueError(f"Frame không hợp lệ: {frame}")
    seq, idx = match.groups()
    files = sorted((data_dir / f"sequence_{seq}" / "lidar").glob("*.bin"))
    if int(idx) >= len(files):
        raise ValueError(f"Không tìm thấy BIN VF cho {frame}")
    path = files[int(idx)]
    if not path.stat().st_size or path.stat().st_size % 16:
        raise ValueError(f"{path}: kích thước BIN không hợp lệ")
    return np.fromfile(path, dtype="<f4").reshape(-1, 4)


def compare_flags(flags, boxes, audit):
    """Quick check on one snapshot. Only meaningful when the audit errors still exist in it;
    on a K2 snapshot they were already fixed, so recall would be near zero by construction."""
    comparable = {(box["frame"], box["id"]) for frame in boxes.values() for box in frame}
    with audit.open(newline="", encoding="utf-8-sig") as handle:
        rows = csv.DictReader(handle)
        if not {"frame", "box_id", "ma_loi"} <= set(rows.fieldnames or ()):
            raise ValueError("Nhật ký thiếu frame, box_id hoặc ma_loi")
        keys = {(r["frame"], r["box_id"], r["ma_loi"]) for r in rows if r["ma_loi"]}
    observed = {key for key in keys if key[:2] in comparable}
    raised = {(f, ident, code) for f, ident, code, _ in flags}
    hits = len(observed & raised)
    return {"khop": hits, "audit_so_duoc": len(observed), "audit_ngoai_mau": len(keys - observed),
            "co_duy_nhat": len(raised), "recall": hits / len(observed) if observed else None,
            "precision": hits / len(raised) if raised else None}


def write_flags(handle, flags):
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(("frame", "box_id", "ma_loi", "luat"))
    writer.writerows(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--audit", type=Path,
                        help="Chỉ để thử nhanh trên MỘT snapshot chưa sửa. Recall/precision cho báo cáo: "
                             "dùng scripts/script_eval.py (chạy trên snapshot T và K1, không phải K2)")
    parser.add_argument("--out", type=Path, help="Ghi cờ CSV UTF-8 trực tiếp vào tệp")
    parser.add_argument("--profile", choices=sorted(PROFILES), default=PROFILE,
                        help="don_a cho Vòng 2 (30 m, ±5%%/±10%%), vong1 để chạy lại cấu hình Vòng 1")
    args = parser.parse_args()
    apply_profile(args.profile)
    rules = [(f"R_{name[5:].upper()}", rule) for name, rule in globals().items()
             if name.startswith("rule_") and callable(rule)]
    try:
        boxes = load_snapshot(args.snapshot)
        flags = []
        for frame, rows in boxes.items():
            ctx = Context(load_points(args.data_vf, frame), rows)
            for box in rows:
                for label, rule in rules:
                    flags.extend((frame, box["id"], code, label) for code in rule(box, ctx))
        summary = {"profile": PROFILE, "cuboid": sum(map(len, boxes.values())), "co": len(flags)}
        if args.audit:
            summary.update(compare_flags(flags, boxes, args.audit))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    if args.out:
        with args.out.open("w", encoding="utf-8", newline="") as handle:
            write_flags(handle, flags)
    else:
        write_flags(sys.stdout, flags)
    print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)


if __name__ == "__main__":
    main()
