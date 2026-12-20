# kkultem-links

## 상품별 공유 링크 (스레드·인스타 미리보기용)

`https://shop.brantic.co.kr/p/<번호>/` 를 글에 붙이면 미리보기 카드에 그 상품 사진과 이름이 뜬다.
쿠팡 파트너스 링크(link.coupang.com)는 SNS 미리보기에 쿠팡 로고만 나오기 때문.
페이지는 자동 이동하지 않고, 방문자가 "쿠팡에서 보기"를 눌러야 이동한다(강제 리다이렉트는 파트너스 규정 위반).

- 페이지 다시 만들기: `python tools/build_product_pages.py` (index.html 의 items 기준)
- 카드 사진 만들기: `python tools/make_og_images.py "D:\1.쇼츠자동화\일본꿀템"` → `img/<번호>.jpg`
