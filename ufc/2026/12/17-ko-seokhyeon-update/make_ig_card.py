"""Build a 1080x1080 Instagram feed card for the 고석현 2026 review post."""
from PIL import Image, ImageDraw, ImageFont

W = H = 1080
WHITE = (255, 255, 255)
ACCENT = (251, 146, 60)     # #FB923C orange, matches the right-side cage light
MUTED = (226, 232, 240)     # #E2E8F0
FAINT = (148, 163, 184)     # #94A3B8

FONT_B = "/workspace/.fonts/NotoSansCJKkr-Bold.otf"
FONT_R = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf"


def f(size, bold=False):
    return ImageFont.truetype(FONT_B if bold else FONT_R, size)


src = Image.open("downloads/ufc-promo/cover.jpg").convert("RGB")
# 1200x1600 -> square crop keeping the two fighters centred in the lower-middle frame
crop_top = 150
card = src.crop((0, crop_top, 1200, crop_top + 1200)).resize((W, H), Image.LANCZOS)

# bottom gradient so the title reads over the mesh
overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
od = ImageDraw.Draw(overlay)
for y in range(H - 520, H):
    a = int(232 * ((y - (H - 520)) / 520) ** 1.25)
    od.line([(0, y), (W, y)], fill=(8, 12, 20, a))
card = Image.alpha_composite(card.convert("RGBA"), overlay).convert("RGB")

d = ImageDraw.Draw(card)


def text(xy, s, size, color, bold=False):
    d.text(xy, s, font=f(size, bold), fill=color,
           stroke_width=3 if bold else 0, stroke_fill=(8, 12, 20) if bold else None)


# top kicker badge
d.rounded_rectangle([56, 56, 300, 116], radius=30, fill=(8, 12, 20))
text((78, 74), "UFC · 2026 결산", 30, WHITE, bold=True)

# title block
d.rounded_rectangle([56, 700, 136, 710], radius=5, fill=ACCENT)
text((56, 736), "고석현 UFC 2026", 82, WHITE, bold=True)
text((56, 832), "3승 1패 총정리", 82, ACCENT, bold=True)
text((56, 950), "갈비뼈 부상 → 첫 패 → 투르만 30-27 완승", 34, MUTED)
text((56, 1004), "2027년 1월 빅매치 승부 예측은 프로필 링크", 28, FAINT)

out = "work/ufc-promo/ig-cover.jpg"
card.save(out, "JPEG", quality=92, optimize=True, progressive=True)
print("saved", out, card.size)
