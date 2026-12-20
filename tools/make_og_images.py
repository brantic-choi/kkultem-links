"""PC의 상품 사진 폴더에서 미리보기 카드용 사진(img/N.jpg, 1200x630)을 만든다.

사용: python tools/make_og_images.py "D:\\1.쇼츠자동화\\일본꿀템"
폴더 구조: <카테고리>\\<N>_<상품명>\\<N>.jpg (png/webp 도 됨). 'N' 으로 시작하는 첫 사진을 쓴다.
사진을 흰 배경 1200x630 가운데에 비율 유지로 넣는다(스레드 카드가 가로형이라 잘리지 않게).
"""
import os, re, sys
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H, PAD = 1200, 630, 30
EXT = (".jpg", ".jpeg", ".png", ".webp")

def find_photos(base):
    found = {}
    for dirpath, _, files in os.walk(base):
        m = re.match(r"^(\d+)_", os.path.basename(dirpath))
        if not m:
            continue
        n = int(m.group(1))
        pics = sorted(f for f in files if f.lower().endswith(EXT) and not f.startswith("잘못된"))
        exact = [f for f in pics if os.path.splitext(f)[0] == str(n)]
        pick = (exact or pics or [None])[0]
        if pick and n not in found:
            found[n] = os.path.join(dirpath, pick)
    return found

def card(path, out):
    im = Image.open(path)
    im = im.convert("RGBA") if im.mode in ("P", "LA", "RGBA") else im.convert("RGB")
    bg = Image.new("RGB", (W, H), "white")
    im.thumbnail((W - 2 * PAD, H - 2 * PAD), Image.LANCZOS)
    x, y = (W - im.width) // 2, (H - im.height) // 2
    bg.paste(im, (x, y), im if im.mode == "RGBA" else None)
    bg.save(out, "JPEG", quality=85, optimize=True)

if __name__ == "__main__":
    base = sys.argv[1]
    os.makedirs(os.path.join(ROOT, "img"), exist_ok=True)
    photos = find_photos(base)
    for n, p in sorted(photos.items()):
        card(p, os.path.join(ROOT, "img", f"{n}.jpg"))
    missing = [n for n in range(1, 101) if n not in photos]
    print(f"만든 사진 {len(photos)}개, 없는 번호: {missing}")
