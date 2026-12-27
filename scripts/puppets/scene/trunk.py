"""The banana trunk (debog) that every puppet is planted in, drawn like the rest of the leather."""
from kit import *
L, H = 1000, 92
def trunk():
    top = [(-L + i * 100, 6 * math.sin(i * 1.7)) for i in range(21)]
    low = [(L - i * 100, H + 5 * math.sin(i * 2.3 + 1)) for i in range(21)]
    body = fix(Polygon(curve(top, n=6) + curve(low, n=6)))
    regs = []
    holes = []
    for x in range(-L + 70, L - 40, 118):
        k = 14 * math.sin(x * .013)
        holes += slits([[(x, 14), (x + 26 + k, 34), (x + 30 + k, 60), (x + 10, 80)]], 4.2, body.buffer(-5))
        holes += slits([[(x + 16, 16), (x + 40 + k, 36), (x + 44 + k, 58), (x + 26, 78)]], 3.6, body.buffer(-5), dash=9)
        holes += [g for g in along(LineString(curve([(x + 62, 22), (x + 74 + k, 44), (x + 66, 70)], False, 8)), scale_seq(SEQ["bubukan"], .8), body.buffer(-5))]
    regs.append(R(body, "green", holes, bands=5, bw=7))
    for s in (-1, 1):
        for rx, ramp in ((26, "white"), (15, "green"), (7, "white")):
            regs.append(R(ellipse(s * (L - 3), H / 2, rx, H / 2 * rx / 27, 0), ramp, [], bands=3, bw=2))
    return regs
