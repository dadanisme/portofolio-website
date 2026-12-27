"""One seamless cloth in the sekar jagad manner: seven patches, one motif of the game per patch.
R = wax lines, G = brown ground, B = distance to the nearest patch border."""
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

MOTIF = Path(__file__).parent / "motif"
N = 1024
def noise(cells, seed):
    r = np.random.default_rng(seed).random((cells, cells))
    g = np.arange(N) * cells / N; i = g.astype(int); f = g - i; f = f * f * (3 - 2 * f)
    a = r[np.ix_(i, i)]; b = r[np.ix_(i, (i + 1) % cells)]; c = r[np.ix_((i + 1) % cells, i)]; d = r[np.ix_((i + 1) % cells, (i + 1) % cells)]
    fx, fy = f[None, :], f[:, None]
    return (a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy
def clouds():
    src = Image.open(MOTIF / "mega.png"); c = src.crop((4, 14, 372, 224)).resize((190, 108), Image.LANCZOS)
    im = Image.new("L", (N, N), 0)
    for r in range(-1, 11):
        for q in range(-1, 6): im.paste(255, (q * 204 + (r % 2) * 102 + 74, r * 104 + 26), c)
    return np.asarray(im, float) / 255
def batik(path):
    yy, xx = np.mgrid[0:N, 0:N].astype(float)
    wx = xx + (noise(4, 1) - .5) * 210 + (noise(9, 2) - .5) * 90
    wy = yy + (noise(4, 3) - .5) * 210 + (noise(9, 4) - .5) * 90
    seeds = np.array([(120, 160), (430, 90), (760, 210), (280, 420), (610, 470), (930, 520), (90, 700), (400, 780), (740, 800), (985, 900)], float)
    kind = ["truntum", "parang", "kawung", "mega", "sisik", "slobog", "liris", "truntum", "liris", "kawung"]
    brown = [0, 1, 0, 0, 1, 0, 0, 1, 0, 1]
    d = []
    for sx, sy in seeds:
        dx = np.abs(wx - sx) % N; dx = np.minimum(dx, N - dx); dy = np.abs(wy - sy) % N; dy = np.minimum(dy, N - dy)
        d.append(np.hypot(dx, dy))
    d = np.array(d); order = np.argsort(d, 0); own = order[0]
    s = np.sort(d, 0); edge = (s[1] - s[0]) / 2
    wax = np.zeros((N, N)); ground = np.zeros((N, N))
    size = {"truntum": 512, "parang": 512, "kawung": 256, "mega": 1024, "sisik": 256, "slobog": 512, "liris": 512}
    for i, k in enumerate(kind):
        if k == "mega": wax[own == i] = clouds()[own == i]; ground[own == i] = brown[i]; continue
        a = np.asarray(Image.open(MOTIF / f"{k}.png").resize((size[k],) * 2, Image.LANCZOS), float) / 255
        a = np.tile(a, (N // size[k],) * 2); m = own == i
        wax[m] = a[m]; ground[m] = brown[i]
    fade = np.clip((edge - 11) / 3, 0, 1); wax *= fade
    band = lambda c, w: np.clip(1 - np.abs(edge - c) / w, 0, 1) ** .6
    wax = np.maximum(wax, band(2.5, 3.4)); wax = np.maximum(wax, .85 * band(9.5, 1.6))
    ang = np.arctan2(wy, wx); teeth = (np.sin((xx + yy) * .42) * np.sin((xx - yy) * .42) > .25) & (edge > 4.6) & (edge < 8)
    wax = np.maximum(wax, teeth * .8)
    g = np.pad(ground, 8, mode="wrap"); g = ndi.gaussian_filter(g, 1.4)[8:-8, 8:-8]
    out = np.stack([wax, g, np.clip(edge / 60, 0, 1)], -1)
    im = Image.fromarray((np.clip(out, 0, 1) * 255).astype("uint8"))
    im.save(path, quality=72, method=6)
