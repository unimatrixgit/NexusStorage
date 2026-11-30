#!/usr/bin/env python3
"""Generate Spigot promo images from the bundled pack textures (generic sci-fi theme)."""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = os.path.join(os.path.dirname(__file__), "..", "src/main/resources/pack/assets/nexusstorage/textures")
OUT = os.path.join(os.path.dirname(__file__), "..", "spigot-images")
os.makedirs(OUT, exist_ok=True)
B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
S = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def tex(p, n):
    return Image.open(os.path.join(R, p)).convert("RGBA").resize((n, n), Image.NEAREST)
def bg(w, h):
    im = Image.new("RGB", (w, h))
    px = im.load()
    for y in range(h):
        for x in range(w):
            t = (x / w * .5 + y / h * .5)
            px[x, y] = (int(8 + 14 * t), int(10 + 20 * t), int(28 + 46 * t))
    d = ImageDraw.Draw(im)
    for x in range(0, w, 40): d.line([(x, 0), (x, h)], fill=(20, 32, 58))
    for y in range(0, h, 40): d.line([(0, y), (w, y)], fill=(20, 32, 58))
    return im
def glow(im, cx, cy, r, col):
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col + (110,))
    g = g.filter(ImageFilter.GaussianBlur(r / 2))
    im.paste(g, (0, 0), g)
def put(im, t, x, y):
    sh = Image.new("RGBA", t.size, (0, 0, 0, 120)); sh.putalpha(t.split()[3].point(lambda a: a // 2))
    im.paste(sh, (x + 6, y + 8), sh); im.paste(t, (x, y), t)
def text(d, xy, s, size, fill, bold=True, anchor="la"):
    d.text(xy, s, font=ImageFont.truetype(B if bold else S, size), fill=fill, anchor=anchor)

chest, hop, beacon = tex("block/quantum_chest_front.png", 256), tex("block/turbo_hopper_3.png", 256), tex("block/stasis_beacon_crystal.png", 256)
tool = tex("item/calibrator.png", 256)

# icon 128x128
ic = bg(128, 128).convert("RGBA"); glow(ic, 64, 64, 46, (70, 190, 255)); ic.paste(chest.resize((88, 88), Image.NEAREST), (20, 22), chest.resize((88, 88), Image.NEAREST))
ic.convert("RGB").save(f"{OUT}/icon_128.png")

# banner 1200x400
W, H = 1200, 400; b = bg(W, H).convert("RGBA")
glow(b, 900, 200, 150, (70, 190, 255)); glow(b, 1100, 90, 80, (200, 90, 255))
put(b, chest.resize((220, 220), Image.NEAREST), 760, 90); put(b, hop.resize((140, 140), Image.NEAREST), 1000, 40); put(b, beacon.resize((140, 140), Image.NEAREST), 1000, 215)
d = ImageDraw.Draw(b)
text(d, (60, 90), "NexusStorage", 82, (235, 245, 255)); d.rectangle([62, 195, 440, 200], fill=(70, 190, 255))
text(d, (62, 220), "Linked storage. Fast hoppers. Auto-crafting.", 30, (170, 205, 235), bold=False)
text(d, (62, 275), "Bedrock-friendly  •  Paper 1.21  •  Built-in resource pack", 22, (120, 160, 200), bold=False)
b.convert("RGB").save(f"{OUT}/banner_1200x400.png")

# feature cards 800x450
def card(name, title, sub, items, col, art):
    w, h = 800, 450; c = bg(w, h).convert("RGBA"); glow(c, 645, 225, 130, col)
    put(c, art.resize((230, 230), Image.NEAREST), 530, 110); d = ImageDraw.Draw(c)
    text(d, (50, 50), title, 46, (235, 245, 255)); d.rectangle([52, 112, 300, 116], fill=col)
    text(d, (50, 135), sub, 22, (170, 205, 235), bold=False)
    for i, s in enumerate(items): text(d, (50, 200 + i * 44), "▸ " + s, 24, (210, 230, 250), bold=False)
    c.convert("RGB").save(f"{OUT}/{name}.png")
card("feature_chest", "Quantum Chest", "Colour-linked wireless storage", ["Three wool pads = 4,096 links", "Same colours share inventory", "Optional private mode"], (70, 190, 255), chest)
card("feature_hopper", "Turbo Hoppers", "Three speed tiers, with filters", ["5 / 10 / 40 items per second", "Whitelist or blacklist filter", "Picks up dropped items"], (255, 190, 70), hop)
card("feature_beacon", "Stasis Beacon", "Vanilla effects, no limits", ["No beam, no sky access needed", "Same pyramid levels and ranges", "Pay with ingots or gems"], (200, 90, 255), beacon)
card("feature_calibrator", "Calibrator", "One tool for every device", ["Left-click opens the panel", "Never used up on right-click", "Works the same on Bedrock"], (90, 255, 160), tool)
print(sorted(os.listdir(OUT)))
