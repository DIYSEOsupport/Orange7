"""Flickering-flame GIFs built from the exact logo images.

The flame (red enamel plus its outline) is lifted out of the medallion, the spot
behind it is filled with surrounding bronze, and the flame's own pixels are then
bent and stretched each frame like a real fire: the base stays put, the tip
darts, licks upward and settles, and the enamel brightens and dims.
Nothing is drawn on top; every flame pixel comes from the logo.

Outputs:
  assets/logo-mark-flicker.gif   medallion only, transparent (used in the site header)
  assets/logo-lockup-flicker.gif medallion + lettering side by side, transparent
  assets/logo-full-flicker.gif   the whole original image (seven_grill_logo.png), red background

Needs: pip install pillow numpy opencv-python-headless
Run from the repo root:  python3 tools/make_flame_gif.py
"""
import math
import cv2
import numpy as np
from PIL import Image

FRAMES, MS = 54, 45                     # 54 frames x 45 ms = ~2.4 s seamless loop


def loop_noise(seed, kmin, kmax, amp):
    """Random-looking motion that still loops: random waves that all repeat within the loop."""
    rng = np.random.default_rng(seed)
    ks = np.arange(kmin, kmax + 1)
    a = rng.normal(0, 1, len(ks)) / ks ** 0.6
    ph = rng.uniform(0, 2 * np.pi, len(ks))
    tt = 2 * np.pi * np.arange(FRAMES) / FRAMES
    v = (a[:, None] * np.sin(ks[:, None] * tt + ph[:, None])).sum(0)
    return v / np.abs(v).max() * amp


STRETCH = loop_noise(11, 3, 14, 0.12)       # tip licks up / settles, quick and uneven
SWAY = loop_noise(23, 2, 12, 5.5)           # px at the tip (medallion at 256 px), darting side to side
RIPPLE = loop_noise(37, 4, 16, 1.8)         # S-bend running up the flame
GLOW = loop_noise(41, 6, 20, 0.18)          # fast flicker of the red


def animate(src, red, patch, S=1.0):
    """src: HxWx4 float image. red: HxW uint8 mask of the red enamel.
    patch: (y0, y1, x0, x1) of plain bronze for grain. S: medallion size / 256."""
    h, w = red.shape
    odd = lambda v: int(round(v)) | 1
    core = (red > 40).astype(np.uint8)
    flame = cv2.dilate(core, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (odd(11 * S),) * 2))
    flame_a = cv2.GaussianBlur(flame.astype(np.float32), (0, 0), 0.8 * S)
    ys, xs = np.nonzero(flame)
    base, tip, cx = ys.max(), ys.min(), xs.mean()

    # Background with the flame removed, filled from surrounding bronze plus its own grain
    hole = cv2.dilate(flame, np.ones((odd(5 * S),) * 2, np.uint8)) * 255
    bg = src.copy()
    bg[..., :3] = cv2.inpaint(src[..., :3].astype(np.uint8), hole, int(6 * S), cv2.INPAINT_TELEA).astype(np.float32)
    y0, y1, x0, x1 = patch
    p = src[y0:y1, x0:x1, :3]
    grain = p - cv2.GaussianBlur(p, (0, 0), 3 * S)
    tile = np.concatenate([grain, grain[:, ::-1]], 1)
    tile = np.concatenate([tile, tile[::-1]], 0)
    grain_full = np.tile(tile, (h // tile.shape[0] + 1, w // tile.shape[1] + 1, 1))[:h, :w]
    holef = cv2.GaussianBlur(hole.astype(np.float32) / 255, (0, 0), 1.5 * S)[..., None]
    bg[..., :3] += grain_full * holef

    layer = src.copy()
    layer[..., 3] = flame_a * src[..., 3]
    redf = red.astype(np.float32) / 255
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    up = np.clip((base - yy) / (base - tip), 0, 1.4)       # 0 at the base, 1 at the tip
    up2 = up ** 1.7

    frames = []
    for i in range(FRAMES):
        t = 2 * math.pi * i / FRAMES
        stretch = 1 + STRETCH[i]
        squeeze = 1 - (stretch - 1) * 0.6                   # thinner when taller
        dx = (SWAY[i] * up2 + RIPPLE[i] * np.sin(up * 4.5 - 9 * t) * up) * S
        sx = cx + (xx - cx - dx) / (1 + (squeeze - 1) * up)
        sy = base - (base - yy) / (1 + (stretch - 1) * up)
        mx, my = sx.astype(np.float32), sy.astype(np.float32)
        moved = np.dstack([cv2.remap(layer[..., c], mx, my, cv2.INTER_LINEAR, borderValue=0) for c in range(4)])
        mred = cv2.remap(redf, mx, my, cv2.INTER_LINEAR, borderValue=0)[..., None]
        g = 1.4 + 0.3 * (stretch - 1) / 0.12 + GLOW[i]
        hot = moved[..., :3].copy()
        hot[..., 0] *= g
        hot[..., 1] *= 1 + (g - 1) * 0.6
        hot[..., 2] *= 1 + (g - 1) * 0.2
        col = moved[..., :3] * (1 - mred) + hot * mred
        a = moved[..., 3:4] / 255
        out = bg.copy()
        out[..., :3] = col * a + bg[..., :3] * (1 - a)
        frames.append(np.clip(out, 0, 255))
    return frames


def save_gif(frames, path):
    """Shared palette (255 colors + 1 transparent) so still parts never shimmer.
    Pixels under 50% opacity become fully transparent; no matte, so no dark edge ring."""
    h, w = frames[0].shape[:2]
    rgb = [Image.fromarray(f[..., :3].astype(np.uint8)) for f in frames]
    clear = [f[..., 3] < 128 for f in frames]
    sheet = Image.new("RGB", (w, h * len(frames)))
    for k, im in enumerate(rgb):
        sheet.paste(im, (0, k * h))
    pal = sheet.quantize(colors=255, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    out = []
    for im, c in zip(rgb, clear):
        q = np.asarray(im.quantize(palette=pal, dither=Image.Dither.NONE)).copy()
        q[c] = 255
        p = Image.fromarray(q, "P")
        p.putpalette(pal.getpalette()[:765] + [0, 0, 0])
        out.append(p)
    out[0].save(path, save_all=True, append_images=out[1:], duration=MS,
                loop=0, transparency=255, disposal=1, optimize=False)
    print("wrote", path, f"{w}x{h}")


def rgba(path):
    return np.asarray(Image.open(path).convert("RGBA")).astype(np.float32)


# 1) Medallion only (header)
mark = rgba("assets/logo-mark.png")
mark_red = np.asarray(Image.open("assets/flame-mask.png").convert("RGBA"))[..., 3]
mark_frames = animate(mark, mark_red, (95, 145, 192, 236))
save_gif(mark_frames, "assets/logo-mark-flicker.gif")

# 2) Medallion + lettering, laid out like the site header (medallion 104 px : lettering 124 px tall, 20 px gap)
word = Image.open("assets/wordmark.webp").convert("RGBA")
WH = round(256 * 124 / 104)
word = np.asarray(word.resize((round(word.width * WH / word.height), WH), Image.LANCZOS)).astype(np.float32)
gap = round(256 * 20 / 104)
canvas_w, canvas_h = 256 + gap + word.shape[1], WH
top = (canvas_h - 256) // 2
lock = []
for f in mark_frames:
    c = np.zeros((canvas_h, canvas_w, 4), np.float32)
    c[top:top + 256, :256] = f
    c[:, 256 + gap:] = word
    lock.append(c)
save_gif(lock, "assets/logo-lockup-flicker.gif")

# 3) The whole original image. The medallion sits at x=293, y=42, 1.99x the header copy
#    (found by matching assets/logo-mark.png against seven_grill_logo.png).
full = rgba("seven_grill_logo.png")
S, OX, OY = 1.99, 293, 42
n = round(256 * S)
red_big = cv2.resize(mark_red, (n, n), interpolation=cv2.INTER_LINEAR)
full_red = np.zeros(full.shape[:2], np.uint8)
full_red[OY:OY + n, OX:OX + n] = red_big
patch = (OY + round(95 * S), OY + round(145 * S), OX + round(192 * S), OX + round(236 * S))
save_gif(animate(full, full_red, patch, S), "assets/logo-full-flicker.gif")
