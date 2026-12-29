"""把小金鱼透明底 PNG 粘贴到场景图上（造型 100% 保持原版）。

用法：
  python paste_fish.py --base 场景图.png --x 420 --y 520 --width 70 --rotate -8 --out 输出.png

参数：
  --base    场景底图路径
  --fish    小金鱼透明底 PNG（默认用 skill 自带的 assets/goldfish-cutout.png）
  --x --y   小金鱼中心点在底图上的像素坐标
  --width   小金鱼目标宽度（像素），高度按比例缩放
  --rotate  旋转角度（逆时针，度），默认 0
  --flip    加此参数则水平翻转（鱼朝左）
  --out     输出路径
"""
import argparse
from pathlib import Path

from PIL import Image

DEFAULT_FISH = Path(__file__).resolve().parent.parent / "assets" / "goldfish-cutout.png"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True)
    ap.add_argument("--fish", default=str(DEFAULT_FISH))
    ap.add_argument("--x", type=int, required=True)
    ap.add_argument("--y", type=int, required=True)
    ap.add_argument("--width", type=int, default=70)
    ap.add_argument("--rotate", type=float, default=0)
    ap.add_argument("--flip", action="store_true")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    base = Image.open(args.base).convert("RGBA")
    fish = Image.open(args.fish).convert("RGBA")

    scale = args.width / fish.width
    fish = fish.resize((args.width, max(1, round(fish.height * scale))), Image.LANCZOS)
    if args.flip:
        fish = fish.transpose(Image.FLIP_LEFT_RIGHT)
    if args.rotate:
        fish = fish.rotate(-args.rotate, expand=True, resample=Image.BICUBIC)

    pos = (round(args.x - fish.width / 2), round(args.y - fish.height / 2))
    base.alpha_composite(fish, pos)
    base.convert("RGB").save(args.out)
    print(f"saved: {args.out} (fish {fish.width}x{fish.height} at {pos})")


if __name__ == "__main__":
    main()
