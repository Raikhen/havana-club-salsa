# Cuts the dancer out of the Library of Congress scan of Massaguer's "Visit Cuba" poster:
# keys out the blue, removes the VISIT / CUBA lettering, repaints the trousers under it
# and redraws the outline where the letters hid it.
import sys
import numpy as np
import torch
import torch.nn.functional as F
from PIL import Image, ImageDraw, ImageFilter

S = 'WORK'
DEBUG = len(sys.argv) > 1 and sys.argv[1] == 'debug'

im = Image.open(S + '/lady/work.png').convert('RGB')
W, H = im.size
rgb = np.asarray(im).astype(np.float32)

SS = 4  # supersampling for hand-drawn masks


def poly(points):
    m = Image.new('L', (W * SS, H * SS), 0)
    ImageDraw.Draw(m).polygon([(x * SS, y * SS) for x, y in points], fill=255)
    return np.asarray(m.resize((W, H), Image.BOX)).astype(np.float32) / 255


def circle(cx, cy, r):
    m = Image.new('L', (W * SS, H * SS), 0)
    ImageDraw.Draw(m).ellipse([(cx - r) * SS, (cy - r) * SS, (cx + r) * SS, (cy + r) * SS], fill=255)
    return np.asarray(m.resize((W, H), Image.BOX)).astype(np.float32) / 255


def stroke(points, width):
    m = Image.new('L', (W * SS, H * SS), 0)
    d = ImageDraw.Draw(m)
    pts = [(x * SS, y * SS) for x, y in points]
    d.line(pts, fill=255, width=int(round(width * SS)), joint='curve')
    r = width * SS / 2
    for x, y in pts:
        d.ellipse([x - r, y - r, x + r, y + r], fill=255)
    return np.asarray(m.resize((W, H), Image.BOX)).astype(np.float32) / 255


# ── hidden edges (work.png pixel coordinates) ───────────────────────────────
def cuff_x(y):  # right edge of the left trouser leg's cuff (measured; flares near the hem)
    return 0.153 * y + 175.66 if y <= 1444 else 396.6 + 0.1847 * (y - 1444)


def leg_x(y):  # right edge of the right leg, knee to the start of the flare (measured)
    return 837.8 - 0.268 * (y - 1260)


def cufftop_y(x):  # upper edge of the right leg's flared cuff (measured)
    return 1520.5 + 0.111 * (x - 908)


def bez(p0, p1, p2, n=24):
    return [((1 - t) ** 2 * p0[0] + 2 * t * (1 - t) * p1[0] + t * t * p2[0],
             (1 - t) ** 2 * p0[1] + 2 * t * (1 - t) * p1[1] + t * t * p2[1]) for t in np.linspace(0, 1, n)]


# lower edge of the right leg's cuff: measured either side of the A, a gentle curve between
CUFFBOT = bez((946, 1844.5), (975, 1822), (1034, 1755))
CUFFBOT_OUT = [(x + 0.85, y + 0.85) for x, y in CUFFBOT]  # just outside it

E = 1.8  # how far outside an edge line the cut runs (half an outline width)

# ── areas that are lettering on the blue background: made transparent ──────
OUT = [
    # between the legs: the V's right half and the first "i"
    [(cuff_x(1452) + E, 1452), (440, 1340), (606, 1340), (609, 1400), (617.5, 1470), (633.75, 1535),
     (652.5, 1600), (671, 1640), (690, 1668), (740, 1700), (740, 1745), (507, 1745), (480, 1680),
     (446.7, 1633), (426, 1593), (cuff_x(1581) + E + 1, 1581)],
    # right of the right leg: second "i" and the T, down to the cuff's upper edge
    [(leg_x(1270) + E, 1270), (1090, 1270), (1090, cufftop_y(1090) - E), (1055, cufftop_y(1055) - E),
     (1000, cufftop_y(1000) - E), (899, cufftop_y(899) - E), (839, 1508.3), (831.5, 1504.5), (825.4, 1498.7),
     (817.3, 1488.7), (803.5, 1478.2), (leg_x(1474.5) + E, 1474.5)],
]

# ── areas that are lettering on the trousers: repainted ────────────────────
half_left = poly([(0, 1200), (leg_x(1200) + E, 1200), (leg_x(1500) + E, 1500), (0, 1500)])
IN = [
    # the V over the left cuff
    poly([(303, 1436), (354, 1394), (364, 1396), (cuff_x(1448) + E, 1448), (cuff_x(1568) + E, 1568),
          (410, 1572), (404, 1566)]),
    # the second i's dot, the part of it over the knee
    circle(808.75, 1318.75, 34) * half_left,
    # the S and the foot of the second i
    poly([(632, 1445), (640, 1395), (660, 1375), (750, 1372), (758, 1385), (760, 1440), (772, 1468),
          (776, 1482), (797, 1492), (819, 1513), (838, 1518), (840, 1510), (899, cufftop_y(899) - E),
          (902, 1525), (935, 1530), (935, 1590), (925, 1612), (845, 1615), (842, 1650), (760, 1656),
          (692, 1650), (688, 1632), (672, 1600), (650, 1530), (634, 1470)]),
    # the foot of the T
    poly([(996, cufftop_y(996) - E), (1058, cufftop_y(1058) - E), (1060, 1546), (1012, 1567), (997, 1545)]),
    # the apex of the A
    poly([(951, 1700), (962, 1684), (974, 1690), (1036, 1747)] + CUFFBOT_OUT[::-1] + [(951, 1846)]) *
    poly([(951, 1680), (1040, 1680), (1040, 1760), (951, 1850)]),
]

# ── outline to redraw where it was hidden ──────────────────────────────────
INK = (34, 30, 40)
STROKES = [
    ([(cuff_x(1436), 1436), (cuff_x(1444), 1444), (cuff_x(1570), 1570)], 5.0, INK),
    ([(leg_x(1282), 1282), (leg_x(1358), 1358)], 4.6, INK),
    ([(836, 1509.3), (870, 1515.5), (907, cufftop_y(907))], 4.6, INK),
    ([(997, cufftop_y(997)), (1058, cufftop_y(1058))], 4.6, INK),
    (CUFFBOT, 3.4, (30, 38, 78)),
]
# thin seam lines that ran under the letters
SEAMS = [
    ([(314, 1487), (358, 1496.5), (403, 1505.5)], 1.6, (128, 140, 196)),
    ([(950, 1753), (962, 1732), (975, 1711)], 2.0, (172, 144, 136)),
    ([(1050.5, 1542), (1052, 1568)], 1.8, (178, 156, 156)),
]

out_mask = np.clip(sum(poly(p) for p in OUT), 0, 1)
in_mask = np.clip(sum(IN), 0, 1)
stroke_layers = [(stroke(p, w), c) for p, w, c in STROKES]
stroke_mask = np.clip(sum(m for m, _ in stroke_layers), 0, 1)

if DEBUG:
    dbg = rgb.copy()
    for m, c in ((out_mask, (0, 255, 255)), (in_mask, (255, 255, 0)), (stroke_mask, (255, 0, 255))):
        a = m[..., None] * (0.45 if c != (255, 0, 255) else 0.9)
        dbg = dbg * (1 - a) + np.array(c, np.float32) * a
    Image.fromarray(dbg.astype(np.uint8)).save(S + '/lady/debug.png')
    sys.exit()

# ── key out the blue ───────────────────────────────────────────────────────
c0 = np.array([0, 60, 132], np.float32)
c1 = np.array([8, 88, 168], np.float32)
ab = c1 - c0
t = np.clip(((rgb - c0) @ ab) / (ab @ ab), -0.4, 1.4)
near = c0 + t[..., None] * ab
d = np.linalg.norm((rgb - near) * np.array([2.5, 1, 1], np.float32), axis=-1)
alpha = np.clip((d - 30) / (72 - 30), 0, 1)
alpha = alpha * alpha * (3 - 2 * alpha)
# nothing of the figure is near the poster's paper border
alpha[:28] = 0; alpha[1910:] = 0; alpha[:, :44] = 0; alpha[:, 1331:] = 0


def T(a):
    return torch.from_numpy(np.ascontiguousarray(a))[None, None]


def dilate(m, r):
    return F.max_pool2d(m, 2 * r + 1, 1, r)


def erode(m, r):
    return -F.max_pool2d(-m, 2 * r + 1, 1, r)


# the big black CUBA letters: solid black, far thicker than any outline
black = T((rgb.max(-1) < 62).astype(np.float32))
black[:, :, :1690, :] = 0
blob = dilate(erode(black, 7), 11)[0, 0].numpy()

alpha = alpha * (1 - out_mask) * (1 - blob * (1 - in_mask))

# ── repaint the trousers under the letters ─────────────────────────────────
lum = rgb.min(-1)
R_, G_, B_ = rgb[..., 0], rgb[..., 1], rgb[..., 2]
zone = dilate(T((in_mask > 0.01).astype(np.float32)), 12)[0, 0].numpy() > 0
letter = (((R_ > 120) & (G_ < 115) & (B_ < 110) & (R_ - G_ > 55)) | (blob > 0.5)) & (dilate(T((in_mask > 0.01).astype(np.float32)), 4)[0, 0].numpy() > 0)
# repaint the letters plus their soft halo (10 px), never the figure's own dark outlines
grown = dilate(T(letter.astype(np.float32)), 10)[0, 0].numpy() > 0
hole = (grown & zone & (alpha > 0.5) & ((lum > 150) | letter)) | ((in_mask > 0.01) & (lum <= 150))
hole = hole.astype(np.float32)
clean = (alpha > 0.98) & (lum > 165) & (R_ - B_ < 70) & (blob < 0.5) & (hole < 0.5) & ~letter
source = erode(T(clean.astype(np.float32)), 1)[0, 0].numpy()

col = T(rgb.transpose(2, 0, 1))[0].contiguous()  # 1,3,H,W
ys_, xs_ = np.where(hole > 0)
y0, y1, x0, x1 = ys_.min() - 40, ys_.max() + 40, xs_.min() - 40, xs_.max() + 40
cc = col[..., y0:y1, x0:x1].clone()
hc = T(hole)[..., y0:y1, x0:x1].clone()
sc = T(source)[..., y0:y1, x0:x1].clone()
mean = ((cc * sc).sum((2, 3)) / sc.sum()).view(1, 3, 1, 1)
K3 = torch.ones(3, 1, 3, 3) / 9
K1 = torch.ones(1, 1, 3, 3) / 9


def relax(v, fixed, h, dom, iters):
    den = F.conv2d(dom, K1, padding=1).clamp(min=1e-6)
    for _ in range(iters):
        v = fixed * (1 - h) + (F.conv2d(v * dom, K3, padding=1, groups=3) / den) * h
    return v


# coarse solve first (holes are a few hundred pixels wide), then refine at full size
f = 4
dom = (sc + hc).clamp(max=1)
dom4 = F.avg_pool2d(dom, f, ceil_mode=True)
h4 = (F.avg_pool2d(hc, f, ceil_mode=True) > 0.01).float()
s4w = F.avg_pool2d(sc * (1 - hc), f, ceil_mode=True)
c4 = F.avg_pool2d(cc * sc * (1 - hc), f, ceil_mode=True) / s4w.clamp(min=1e-6)
c4 = torch.where(s4w > 1e-4, c4, mean.expand_as(c4))
d4 = ((dom4 > 0.2) | (h4 > 0)).float()
v4 = relax(c4 * (1 - h4) + mean * h4, c4, h4, d4, 6000)
up = F.interpolate(v4, size=cc.shape[-2:], mode='bilinear', align_corners=False)
vc = relax(cc * (1 - hc) + up * hc, cc, hc, dom, 300)
v = col.clone()
v[..., y0:y1, x0:x1] = vc
hm = T(hole)
rng = np.random.default_rng(7)
grain = torch.from_numpy(rng.normal(0, 1.6, (1, 1, H, W)).astype(np.float32))
grain = F.avg_pool2d(grain, 3, 1, 1) * 2.2
v = v + grain * hm
out = v[0].numpy().transpose(1, 2, 0)
alpha = np.maximum(alpha, in_mask)

# seams, then the outline, on top
for pts, w, c in SEAMS:
    m = stroke(pts, w)[..., None] * 0.8
    out = out * (1 - m) + np.array(c, np.float32) * m
for m, c in stroke_layers:
    out = out * (1 - m[..., None]) + np.array(c, np.float32) * m[..., None]
alpha = np.maximum(alpha, stroke_mask)

# ── keep only the figure itself (drops dust specks and stray bits) ─────────
solid = T((alpha > 0.5).astype(np.float32))
core = erode(solid, 2)
ci = Image.fromarray((core[0, 0].numpy() * 255).astype(np.uint8)).copy()
ImageDraw.floodfill(ci, (695, 1105), 128)
reach = T((np.asarray(ci) == 128).astype(np.float32))
for i in range(14):  # grow back into thin parts (hat fringe tips), but not far
    reach = dilate(reach, 1) * solid
keep = dilate(reach, 2)[0, 0].numpy()
alpha = alpha * keep

# transparency that cannot be reached from outside the figure is a keying mistake
# (dark folds of the blue scarf), unless it is a real gap (hat fringe, between arm and hat)
empty = T((alpha < 0.5).astype(np.float32))
ei = Image.fromarray((empty[0, 0].numpy() * 255).astype(np.uint8)).copy()
ImageDraw.floodfill(ei, (2, 2), 128)
outside = T((np.asarray(ei) == 128).astype(np.float32))
enclosed = (empty - outside).clamp(min=0)
scarf_box = torch.zeros_like(empty)
scarf_box[0, 0, 520:860, 380:820] = 1
enclosed = dilate(enclosed * scarf_box, 2)[0, 0].numpy()
print('filled scarf px', int(enclosed.sum()))
alpha = np.maximum(alpha, enclosed)
out = np.where(enclosed[..., None] > 0, rgb, out)

# smooth the edge slightly so paper speckle does not make it ragged
al = Image.fromarray((alpha * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.1))
al = np.asarray(al).astype(np.float32) / 255
al = np.clip((al - 0.30) / 0.40, 0, 1)
alpha = al * al * (3 - 2 * al)

# ── clean the edge: remove blue fringing from half-transparent pixels ──────
a3 = alpha[..., None]
bg = near
unmixed = (out - (1 - a3) * bg) / np.clip(a3, 0.2, 1)
edge = (alpha < 0.995)[..., None]
out = np.where(edge, np.clip(unmixed, 0, 255), out)

rgba = np.dstack([np.clip(out, 0, 255), alpha * 255]).astype(np.uint8)
res = Image.fromarray(rgba, 'RGBA')
ys, xs = np.where(alpha > 0.02)
box = (xs.min() - 6, ys.min() - 6, xs.max() + 7, ys.max() + 7)
res = res.crop(box)
res.save(S + '/lady/lady-full.png')
print('cut-out', res.size, 'box', box)
