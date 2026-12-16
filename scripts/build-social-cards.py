from pathlib import Path
from io import BytesIO
from urllib.request import Request, urlopen
from PIL import Image, ImageOps, ImageDraw
import cairosvg
import re

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
SCALE = 2
W, H, BASE = 144*SCALE, 144*SCALE, 66*SCALE
RADIUS = 13*SCALE
profiles = [
    ("reddit", "https://styles.redditmedia.com/t5_kullzx/styles/profileIcon_s7hcexqqot0i1.jpg?frame=1&auto=webp&crop=256%3A256%2Csmart&s=5a099b3edc14ed1edb8d169ff7577bebdd467095", "https://www.reddit.com/user/SAMESOUSEI/", "Reddit — u/SAMESOUSEI"),
    ("x", "https://pbs.twimg.com/profile_images/2133203200014495745/B0rNnOPO.png", "https://x.com/alexkosupure", "X — @alexkosupure"),
]
for key, photo_url, profile_url, label in profiles:
    req = Request(photo_url, headers={"User-Agent":"Mozilla/5.0"})
    with urlopen(req, timeout=45) as response:
        photo = Image.open(BytesIO(response.read())).convert("RGBA")
    if min(photo.size) < 100:
        raise RuntimeError(f"Avatar unexpectedly small: {key} {photo.size}")
    photo = ImageOps.fit(photo, (W,H), method=Image.Resampling.LANCZOS)
    # Round the upper corners only. The image and lower base meet seamlessly.
    mask = Image.new("L",(W,H),0)
    d = ImageDraw.Draw(mask)
    d.rounded_rectangle((0,0,W-1,H-1),radius=RADIUS,fill=255)
    d.rectangle((0,RADIUS,W-1,H-1),fill=255)
    photo.putalpha(mask)
    base = Image.open(BytesIO(cairosvg.svg2png(url=str(ASSETS / f"{key}-base.svg"),output_width=W,output_height=BASE))).convert("RGBA")
    card = Image.new("RGBA",(W,H+BASE),(0,0,0,0))
    card.alpha_composite(photo,(0,0))
    card.alpha_composite(base,(0,H))
    card.save(ASSETS/f"{key}-integrated.png", optimize=True)
    print(f"{key}: original avatar loaded; card saved at {card.size}")
links = [
    f'<a href="{url}"><img src="./assets/{key}-integrated.png" width="144" height="210" alt="{label}" /></a>'
    for key, _, url, label in profiles
]
block = '<p align="center">\n' + '\n&nbsp;&nbsp;&nbsp;&nbsp;\n'.join(links) + '\n</p>'
readme = ROOT / "README.md"
source = readme.read_text(encoding="utf-8")
pattern = r'<p align="center">\s*<a href="https://www\.reddit\.com/user/SAMESOUSEI/">[\s\S]*?</p>'
result, count = re.subn(pattern, lambda _:block, source, count=1)
if count != 1:
    raise RuntimeError("Social profile block not found; README unchanged")
readme.write_text(result,encoding="utf-8")
