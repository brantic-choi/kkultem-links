"""상품별 공유 페이지(p/N/index.html)를 만든다.

스레드·인스타·카톡에 링크를 붙이면 미리보기 카드에 그 상품 사진과 이름이 뜨도록
og:image / og:title 을 상품마다 따로 넣는다. 사진은 img/N.jpg (1200x630 권장).
쿠팡 파트너스 규정상 자동 이동(강제 리다이렉트)은 금지라서, 방문자가 버튼을 눌러야 쿠팡으로 간다.

실행: python tools/build_product_pages.py   (index.html 의 items 목록을 읽음)
"""
import html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://shop.brantic.co.kr"
DISCLOSURE = "이 포스팅은 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다."

src = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
items = json.loads(re.search(r"const items = (\[.*?\]);", src, re.S).group(1))

TPL = """<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="일본꿀템 상점">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta property="og:image:secure_url" content="{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{name_a}">
<meta property="og:locale" content="ko_KR">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{img}">
<link rel="canonical" href="{url}">
<style>
:root{{color-scheme:dark}}*{{box-sizing:border-box}}
body{{margin:0;background:#160d2c;color:#f3eeff;font:16px/1.5 "Apple SD Gothic Neo","Malgun Gothic",sans-serif}}
main{{max-width:560px;margin:0 auto;padding:16px}}
.ph{{width:100%;aspect-ratio:1200/630;object-fit:contain;background:#fff;display:block}}
.no{{color:#ffd23c;font-weight:700;margin:14px 0 0}}
h1{{font-size:24px;line-height:1.3;margin:4px 0}}
.br{{color:#b9acd9;margin:0 0 16px}}
.go{{display:block;text-align:center;font-size:19px;font-weight:700;padding:16px;background:#ff4678;color:#160d2c;text-decoration:none;border-radius:6px}}
.go:focus-visible{{outline:3px solid #3ce6ff;outline-offset:2px}}
.note{{font-size:13px;color:#b9acd9;border:1px solid #3a2a60;padding:10px 12px;margin:16px 0;background:#1c1236}}
.all{{color:#3ce6ff}}
</style></head><body><main>
<img class="ph" src="{img_rel}" alt="{name_a}" onerror="this.remove()">
<p class="no">{n}번 상품</p>
<h1>{name}</h1>
<p class="br">{brand} · {cat}</p>
<a class="go" href="{u}" rel="sponsored nofollow noopener">쿠팡에서 보기</a>
<p class="note">{disc}</p>
<p><a class="all" href="../../">다른 상품 보기</a></p>
</main></body></html>
"""

for it in items:
    n = it["n"]
    e = html.escape
    title = f"[{n}번] {it['name']} | 일본꿀템 상점"
    desc = f"{it['brand']} {it['name']} · 일본꿀템 상점 {n}번 상품"
    out = TPL.format(
        title=e(title), desc=e(desc), url=f"{SITE}/p/{n}/", img=f"{SITE}/img/{n}.jpg",
        img_rel=f"../../img/{n}.jpg", name=e(it["name"]), name_a=e(it["name"]), n=n,
        brand=e(it["brand"]), cat=e(it["c"]), u=e(it["u"]), disc=e(DISCLOSURE))
    d = os.path.join(ROOT, "p", str(n))
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(out)
print(f"{len(items)}개 상품 페이지 생성")
