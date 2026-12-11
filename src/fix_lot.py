"""Apply batch-level fixes to a lot's prelabel.json and write lo<n>_fixed.json.

Examples:
    python src/fix_lot.py data/lo1/prelabel.json --dz -0.35 --out ket-qua/lo1_fixed.json
    python src/fix_lot.py data/lo2/prelabel.json --dyaw 1.5708 --out ket-qua/lo2_fixed.json
"""

import argparse
import json
import math
from pathlib import Path

from batch_checks import SIZES


def fix_boxes(doc, dx=0.0, dy=0.0, dz=0.0, dyaw=0.0, clamp_size=False):
    """Return a copy of doc with batch offsets/clamping applied to all boxes."""
    out = json.loads(json.dumps(doc))
    for items in out.get("frames", {}).values():
        for box in items:
            box["x"] = round(float(box["x"]) + dx, 4)
            box["y"] = round(float(box["y"]) + dy, 4)
            box["z"] = round(float(box["z"]) + dz, 4)
            box["yaw"] = round((float(box["yaw"]) + dyaw) % math.tau, 4)
            if clamp_size and box.get("label") in SIZES:
                for key, (low, high) in zip(("length", "width", "height"), SIZES[box["label"]]):
                    box[key] = round(max(low, min(high, float(box[key]))), 4)
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("input", type=Path, help="đường dẫn tới prelabel.json")
    parser.add_argument("--out", type=Path, required=True, help="đường dẫn xuất lo<n>_fixed.json")
    parser.add_argument("--dx", type=float, default=0.0, help="độ dịch trục x (m)")
    parser.add_argument("--dy", type=float, default=0.0, help="độ dịch trục y (m)")
    parser.add_argument("--dz", type=float, default=0.0, help="độ dịch trục z (m)")
    parser.add_argument("--dyaw", type=float, default=0.0, help="góc xoay thêm yaw (rad)")
    parser.add_argument("--clamp-size", action="store_true", help="ép kích thước l/w/h về khoảng bảng 4.3")
    args = parser.parse_args()

    doc = json.loads(args.input.read_text(encoding="utf-8"))
    fixed = fix_boxes(doc, dx=args.dx, dy=args.dy, dz=args.dz, dyaw=args.dyaw, clamp_size=args.clamp_size)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(fixed, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Đã ghi {args.out}")


if __name__ == "__main__":
    main()
