import numpy as np, cv2, math, sys, subprocess
from PIL import Image

S = 3
W, H, FPS = 1280 * S, 720 * S, 30
T_END = 16.0
TEX = "/home/claude/assets/cc/textures/hires/"
VOY = "/home/claude/assets/n3d/3D Models/Voyager Probe (B)/Voyager Probe (B).png"
rng = np.random.default_rng(21)

def sm(a, b, t):
    x = min(max((t - a) / (b - a), 0.0), 1.0); return x * x * (3 - 2 * x)

def load_tex(name, size=None):
    im = cv2.imread(TEX + name, cv2.IMREAD_UNCHANGED)
    if im.ndim == 2:
        im = cv2.cvtColor(im, cv2.COLOR_GRAY2BGR)
    if im.shape[2] == 4:
        im = im[..., :3]
    im = cv2.cvtColor(im, cv2.COLOR_BGR2RGB)
    if size:
        im = cv2.resize(im, size, interpolation=cv2.INTER_AREA)
    return im

T = {}
def tex(name):
    if name not in T:
        T[name] = load_tex(name)
    return T[name]

def ring_tex(name):
    im = cv2.imread(TEX + name, cv2.IMREAD_UNCHANGED)[0].astype(np.float32) / 255
    rgb = im[:, :3][:, ::-1]; a = im[:, 3]
    return rgb, a

# ---------------- background ----------------
def build_stars():
    PW, PH = W + 200 * S, H + 200 * S
    img = np.zeros((PH, PW, 3), np.float32)
    n = 2600 * S * S
    xs = rng.integers(0, PW, n); ys = rng.integers(0, PH, n)
    b = rng.random(n) ** 4 * 1.2
    temp = rng.random(n)
    col = np.stack([0.85 + 0.15 * temp, 0.85 + 0.05 * rng.random(n), 1.0 - 0.25 * temp], 1)
    img[ys, xs] = b[:, None] * col
    big = rng.random(n) > 0.985
    for x, y, bb, c in zip(xs[big], ys[big], b[big], col[big]):
        cv2.circle(img, (int(x), int(y)), 2, tuple(float(v) * min(1.0, bb + 0.5) for v in c), -1, cv2.LINE_AA)
    yy, xx = np.mgrid[0:PH, 0:PW].astype(np.float32) / S
    band = np.exp(-((yy - (150 + xx * 0.42)) / 90) ** 2)
    nz = np.zeros_like(band)
    for k, s in enumerate([8, 16, 40, 90]):
        sm_ = rng.random((max(2, (720 + 200) // s), max(2, (1280 + 200) // s))).astype(np.float32)
        nz += cv2.resize(sm_, (PW, PH), interpolation=cv2.INTER_CUBIC) * (0.5 ** k)
    nz = (nz - nz.min()) / (nz.max() - nz.min())
    img += (band * cv2.GaussianBlur(nz, (0, 0), 6 * S) ** 2.5 * 0.10)[..., None] * np.array([0.75, 0.68, 0.85])
    dust = band * np.clip(cv2.GaussianBlur(nz, (0, 0), 4 * S) - 0.55, 0, 1) * 1.2
    img *= (1 - dust[..., None] * 0.6)
    return img

def sun_glow(arr, x, y, k):
    yy, xx = np.ogrid[0:H, 0:W]
    yy = yy / S; xx = xx / S; x = x / S; y = y / S
    r2 = (xx - x) ** 2 + (yy - y) ** 2
    g = np.exp(-r2 / (2 * (2.2 + 4 * k) ** 2)) * 3 + np.exp(-r2 / (2 * (25 + 60 * k) ** 2)) * 0.35 * k + np.exp(-r2 / (2 * (200 + 200 * k) ** 2)) * 0.05 * k
    g = g + np.exp(-((yy - y) ** 2) / 2.0) * np.exp(-np.abs(xx - x) / (30 + 90 * k)) * 0.35 * k
    arr += g[..., None] * np.array([1.0, 0.93, 0.80])

# ---------------- sphere renderer ----------------
def body(arr, texture, cx, cy, r, spin=0.0, tilt=0.0, L=(0, 0, 1), atm=None, atm_k=0.0, clouds=None, night=None,
         ring=None, ringB=0.3, ring_in=1.24, ring_out=2.33, lump=0.0, seed=0, gas=False, bright=1.0):
    if r < 0.7:
        x, y = int(cx), int(cy)
        if 0 <= x < W and 0 <= y < H:
            arr[y, x] += 0.6 * bright
        return
    ext = ring_out * 1.02 if ring is not None else (1.25 if atm is not None else 1.02)
    x0, x1 = max(0, int(cx - r * ext) - 2), min(W, int(cx + r * ext) + 3)
    y0, y1 = max(0, int(cy - r * ext) - 2), min(H, int(cy + r * ext) + 3)
    if x1 <= x0 or y1 <= y0:
        return
    ys, xs = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    nx = (xs + 0.5 - cx) / r; ny = (ys + 0.5 - cy) / r
    ct, st = math.cos(tilt), math.sin(tilt)
    ax = nx * ct + ny * st; ay = -nx * st + ny * ct
    rr2 = nx * nx + ny * ny; rr = np.sqrt(rr2)
    if lump > 0:
        th = np.arctan2(ny, nx)
        rs = 1 + lump * (0.5 * np.sin(3 * th + seed) + 0.3 * np.sin(5 * th + 2 * seed) + 0.2 * np.sin(2 * th + 3 * seed))
        rrn = rr / rs
    else:
        rrn = rr
    inside = rrn < 1
    nz = np.sqrt(np.clip(1 - rrn * rrn, 0, 1))
    reg = arr[y0:y1, x0:x1]
    Lx, Ly, Lz = L
    # ring (behind part)
    if ring is not None:
        rcol, ra = ring
        sB = max(abs(math.sin(ringB)), 0.012)
        ry = ay / sB
        rad = np.sqrt(ax * ax + ry * ry)
        idx = (rad - ring_in) / (ring_out - ring_in) * (len(ra) - 1)
        ok = (idx >= 0) & (idx <= len(ra) - 1)
        ii = np.clip(idx, 0, len(ra) - 1).astype(np.int32)
        a_r = np.where(ok, ra[ii], 0) * min(1.0, 0.35 + sB * 2.5)
        c_r = rcol[ii] * (0.55 + 0.6 * max(0.0, Lz)) * bright
        # planet shadow on far ring (approx: behind planet relative to light)
        shadow = np.clip(1 - np.exp(-((ax * Lx + ry * Ly) + 0.2) * 4), 0.25, 1) if Lz < 0.9 else 1
        back = a_r * (ry < 0)
        reg[:] = reg * (1 - back[..., None]) + c_r * back[..., None]
    if inside.any():
        lat = np.arcsin(np.clip(-ay / np.maximum(1e-6, (rr / np.maximum(rrn, 1e-6))), -1, 1))
        lon = np.arctan2(ax, np.maximum(nz, 1e-4)) + spin
        th_, tw_ = texture.shape[:2]
        u = (((lon / (2 * math.pi) + 0.5) % 1.0) * (tw_ - 1)).astype(np.float32)
        v = ((0.5 - lat / math.pi) * (th_ - 1)).astype(np.float32)
        col = cv2.remap(texture, u, v, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP).astype(np.float32) / 255
        if clouds is not None:
            uc = (((lon + 0.02 / (1e-3 + 1) - spin * 0.15) / (2 * math.pi) + 0.5) % 1.0 * (clouds.shape[1] - 1)).astype(np.float32)
            c = cv2.remap(clouds, uc, v, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP).astype(np.float32) / 255
            c = c[..., 0:1] if c.ndim == 3 else c[..., None]
            col = col * (1 - c * 0.9) + c * 0.95
        lam = np.clip(nx * Lx + ny * Ly + nz * Lz, 0, 1)
        shade = 0.012 + 1.15 * lam ** 0.85
        if gas:
            shade = shade * (0.65 + 0.35 * nz)
        rgb = col * shade[..., None] * bright
        if night is not None:
            nl = cv2.remap(night, u, v, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP).astype(np.float32) / 255
            rgb += nl * (np.clip(1 - lam * 4, 0, 1) ** 2)[..., None] * 0.9 * np.array([1.0, 0.8, 0.5])
        edge = np.clip((1 - rrn) * r * (1.0 if lump == 0 else 1.0), 0, 1)
        reg[:] = reg * (1 - edge[..., None]) + rgb * edge[..., None]
    if atm is not None:
        litr = np.clip((nx * Lx + ny * Ly) / np.maximum(rr, 1e-3) * 0.9 + Lz * 0.6 + 0.15, 0, 1)
        g = np.exp(-np.abs(rr - 1) / (0.018 + 1.2 / r)) * litr
        g += np.exp(-np.clip(rr - 1, 0, None) / 0.05) * (rr >= 1) * litr * 0.5
        reg += g[..., None] * np.array(atm) * atm_k
    if ring is not None:
        front = a_r * (ry >= 0)
        reg[:] = reg * (1 - front[..., None]) + c_r * front[..., None]

# ---------------- Voyager sprite ----------------
def voyager_sprite():
    im = np.asarray(Image.open(VOY).convert("RGBA")).astype(np.float32) / 255
    rgb, a = im[..., :3], im[..., 3]
    # space lighting: sun far left, cool fill
    xs = np.linspace(1.05, 0.55, im.shape[1])[None, :, None]
    rgb = rgb * xs * np.array([0.92, 0.94, 1.0])
    return rgb, a

def paste_rgba(arr, rgb, a, cx, cy, s, ang_deg, blur=0):
    hS, wS = a.shape
    M = cv2.getRotationMatrix2D((wS / 2, hS / 2), ang_deg, s)
    M[0, 2] += cx - wS / 2; M[1, 2] += cy - hS / 2
    rgbw = cv2.warpAffine(rgb, M, (W, H), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR, borderValue=0)
    aw = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR, borderValue=0)
    if blur > 1:
        k = np.zeros((1, int(blur)), np.float32); k[:] = 1 / int(blur)
        rgbw = cv2.filter2D(rgbw, -1, k); aw = cv2.filter2D(aw, -1, k)
    arr[:] = arr * (1 - aw[..., None]) + rgbw * aw[..., None]

# ---------------- scene ----------------
A = {}
def assets():
    if A:
        return
    A["stars"] = build_stars()
    A["voy"] = voyager_sprite()
    A["sat_ring"] = ring_tex("saturn-rings.png")
    A["ura_ring"] = ring_tex("uranus-rings.png")
    A["clouds"] = cv2.imread(TEX + "earth-clouds.png", cv2.IMREAD_UNCHANGED)
    if A["clouds"].ndim == 3:
        A["clouds"] = np.ascontiguousarray(A["clouds"][..., 3] if A["clouds"].shape[2] == 4 else A["clouds"][..., 0])
    A["night"] = load_tex("earth-night.jpg")
    nz = rng.random((720 // 6, 1280 // 6)).astype(np.float32)
    A["veil"] = cv2.resize(cv2.GaussianBlur(nz, (0, 0), 3), (W, H), interpolation=cv2.INTER_CUBIC)
    A["ast"] = load_tex("asteroid.jpg", (1024, 512))
    A["icy"] = load_tex("icy.jpg", (1024, 512))
    # rock swarms: (t0, dur, angle, startdist, rmax, tex, seed)
    rocks = []
    for k in range(22):
        rocks.append((4.7 + rng.random() * 1.3, 0.55 + rng.random() * 0.4, rng.random() * 2 * math.pi, 40 + rng.random() * 60, 8 + rng.random() * 30, "icy", rng.random() * 6))
    for k in range(26):
        rocks.append((12.45 + rng.random() * 0.85, 0.4 + rng.random() * 0.3, rng.random() * 2 * math.pi, 40 + rng.random() * 60, 10 + rng.random() * 55, "ast", rng.random() * 6))
    A["rocks"] = rocks

def vp(t):
    k = sm(3.0, 4.8, t)
    return (300 + 340 * k) * S, (330 + 15 * k) * S

def light_for(x, y, t):
    sx, sy = vp(t)
    dx, dy = (sx - x) / (700 * S), (sy - y) / (700 * S)
    v = np.array([dx, dy, 0.55]); v /= np.linalg.norm(v)
    return tuple(v)

def pass_pos(t, t0, t1, rA, rB, B, offA=(0, 0), ease=1.5):
    p = (t - t0) / (t1 - t0)
    sx, sy = vp(t)
    rA, rB = rA * S, rB * S; B = (B[0] * S, B[1] * S); offA = (offA[0] * S, offA[1] * S)
    r = rA * (rB / rA) ** (p ** 0.85)
    q = p ** ease
    x = sx + offA[0] + (B[0] - sx - offA[0]) * q
    y = sy + offA[1] + (B[1] - sy - offA[1]) * q
    return p, x, y, r

BODIES = [
    # name, tex, t0, t1, rA, rB, B(end), offA, spin0, spinrate, tilt, atm, atm_k, extra, front
    ("pluto", "pluto.jpg", 4.85, 6.9, 10, 560, (-520, 560), (-20, 8), 3.4, 0.25, 0.3, (0.6, 0.7, 1.0), 0.25, {}, 0),
    ("charon", "charon.jpg", 5.05, 6.75, 5, 300, (1750, -220), (25, -10), 1.0, 0.2, 0.0, None, 0, {}, 0),
    ("neptune", "neptune.jpg", 6.25, 8.55, 14, 820, (1950, 700), (15, 6), 0.0, 0.3, 0.45, (0.35, 0.55, 1.0), 0.7, {"gas": True}, 0),
    ("triton", "triton.jpg", 6.7, 8.25, 4, 170, (-380, 170), (-12, 4), 0.0, 0.2, 0.0, (0.7, 0.8, 1.0), 0.15, {}, 1),
    ("uranus", "uranus.jpg", 7.8, 9.75, 12, 680, (-650, -260), (-15, -6), 0.0, 0.25, 1.6, (0.55, 0.85, 1.0), 0.6, {"gas": True, "ring": "ura", "ringB": 1.15, "ring_in": 1.6, "ring_out": 2.05}, 0),
    ("saturn", "saturn.jpg", 9.0, 11.85, 20, 1050, (640, 1650), (8, -18), 0.0, 0.2, -0.32, (1.0, 0.9, 0.7), 0.2, {"gas": True, "ring": "sat"}, 0),
    ("jupiter", "jupiter.jpg", 11.0, 13.0, 18, 1250, (2100, 260), (10, 5), 0.0, 0.45, 0.05, (1.0, 0.9, 0.75), 0.2, {"gas": True}, 0),
    ("io", "io.png", 11.35, 12.7, 5, 190, (-420, 520), (-10, 6), 0.0, 0.2, 0.0, None, 0, {}, 1),
    ("mars", "mars.jpg", 12.95, 14.35, 10, 640, (-720, 640), (-10, 5), 1.0, 0.35, 0.4, (1.0, 0.65, 0.45), 0.35, {}, 0),
]

def frame(i):
    assets()
    t = i / FPS
    sx, sy = vp(t)
    # background with slow drift
    ox = (100 - (sx / S - 300) * 0.25 + t * 1.5) * S; oy = (100 + 4 * math.sin(t * 0.3)) * S
    arr = A["stars"][int(oy):int(oy) + H, int(ox):int(ox) + W].copy()
    sun_glow(arr, sx, sy, 0.15 + 0.85 * sm(4.0, 15.0, t) ** 1.4)
    # heliopause veil 3.7-5.1
    hv = sm(3.7, 4.3, t) * (1 - sm(4.5, 5.1, t))
    if hv > 0:
        yy, xx = np.ogrid[0:H, 0:W]
        d = np.sqrt((xx - sx) ** 2 + (yy - sy) ** 2) / S
        R = 80 + 1500 * sm(3.7, 5.1, t) ** 1.5
        band = np.exp(-((d - R) / (160 + R * 0.35)) ** 2)
        veil = 0.5 + A["veil"]
        arr += (band * veil * hv * 0.08)[..., None] * np.array([0.45, 0.55, 1.0])
        arr += (hv * 0.004) * np.array([0.3, 0.35, 0.8])
    # dust streaks for speed
    speed = (sm(3.5, 6, t) * 0.6 + sm(9, 13.3, t) * 0.4 + sm(12.4, 13.0, t) * (1 - sm(13.2, 13.6, t)) * 0.8) * (1 - 0.85 * sm(13.5, 14.0, t))
    if speed > 0.05:
        rs = np.random.default_rng(int(t * 3))
        lay = np.zeros_like(arr)
        for k in range(60):
            ang = rs.random() * 2 * math.pi; ph = (rs.random() + t * (0.6 + 1.6 * speed)) % 1.0
            d0 = (40 + 900 * ph ** 2) * S; L_ = (8 + 120 * speed * ph) * S
            x0_, y0_ = sx + math.cos(ang) * d0, sy + math.sin(ang) * d0
            x1_, y1_ = sx + math.cos(ang) * (d0 + L_), sy + math.sin(ang) * (d0 + L_)
            c = 0.25 * ph * speed
            cv2.line(lay, (int(x0_), int(y0_)), (int(x1_), int(y1_)), (c, c, c * 1.1), 2, cv2.LINE_AA)
        arr += lay
    # gather bodies
    draws = []
    for (name, tx, t0, t1, rA, rB, B, offA, sp0, spr, tilt, atm, atm_k, ex, front) in BODIES:
        if t0 <= t <= t1:
            p, x, y, r = pass_pos(t, t0, t1, rA, rB, B, offA)
            draws.append((front, r, name, tx, x, y, sp0 + spr * (t - t0), tilt, atm, atm_k, ex, p))
    for (t0, dur, ang, d0, rmax, tx, seed) in A["rocks"]:
        if t0 <= t <= t0 + dur:
            p = (t - t0) / dur
            dist = d0 * S / (1 - 0.93 * p)
            r = (1 + rmax * p ** 2.5) * S
            draws.append((2, r, "rock", tx, sx + math.cos(ang) * dist * 1.4, sy + math.sin(ang) * dist, seed + t, 0, None, 0, {"lump": 0.18, "seed": seed}, p))
    draws.sort(key=lambda d: (d[0], d[1]))
    for (front, r, name, tx, x, y, spin, tilt, atm, atm_k, ex, p) in draws:
        L = light_for(x, y, t)
        texture = A[tx] if tx in ("ast", "icy") else tex(tx)
        ring = None; rB_ = 0.3; rin, rout = 1.24, 2.33
        if ex.get("ring") == "sat":
            ring = A["sat_ring"]; rB_ = 0.48 * (1 - p) ** 1.3 + 0.015
        elif ex.get("ring") == "ura":
            ring = A["ura_ring"]; rB_ = ex["ringB"]; rin, rout = ex["ring_in"], ex["ring_out"]
        body(arr, texture, x, y, r, spin, tilt, L, atm, atm_k, ring=ring, ringB=rB_, ring_in=rin, ring_out=rout,
             lump=ex.get("lump", 0), seed=ex.get("seed", 0), gas=ex.get("gas", False), bright=0.38 if name == "rock" else 1.0)
    # Saturn ring particles flicking past
    if 11.2 <= t <= 11.9:
        rs = np.random.default_rng(i)
        kk = math.sin(math.pi * (t - 11.2) / 0.7)
        for k in range(16):
            x_, y_ = rs.random() * W, rs.random() * H
            L_ = (30 + 90 * rs.random()) * S
            c = (0.25 + 0.35 * rs.random()) * kk
            cv2.line(arr, (int(x_), int(y_)), (int(x_ + L_ * 0.3), int(y_ + L_)), (c * 0.9, c * 0.85, c * 0.7), 2, cv2.LINE_AA)
    # Moon + Earthrise 13.85-15.3, then dive to 16
    if t >= 13.85:
        e = tex("earth.png")
        rise = sm(14.1, 15.0, t)
        er = (120 + 140 * rise) * S
        ex_, ey_ = 640 * S, (640 - 330 * rise) * S
        dive = sm(15.0, 16.0, t)
        er = er * (1 + 30 * dive ** 2.5)
        ey_ = ey_ + (360 * S - ey_) * dive
        body(arr, e, ex_, ey_, er, 2.2 + 0.05 * t, 0.41, light_for(ex_ - 200 * S, ey_ - 60 * S, t), (0.35, 0.6, 1.0), 1.0, clouds=A["clouds"], night=A["night"])
        mr = 1300 * S
        my = (760 + 1300 - 230 * sm(13.85, 14.5, t) + 900 * sm(14.95, 15.6, t)) * S
        body(arr, tex("moon.jpg"), 640 * S, my, mr, 0.4 + 0.02 * t, 0.0, (-0.45, -0.35, 0.82))
    # Voyager
    if t < 4.8:
        rgb, a = A["voy"]
        pz = sm(3.0, 4.7, t)
        s = (0.66 + 0.02 * t + 2.3 * pz ** 2) * S
        cx = (760 + 15 * math.sin(t * 0.5) + 1300 * pz ** 2) * S
        cy = (330 + 8 * math.sin(t * 0.37) + 500 * pz ** 2) * S
        paste_rgba(arr, rgb, a, cx, cy, s, -4 + 3 * math.sin(t * 0.35) - 12 * pz, blur=(1 + 40 * pz ** 2) * S)
    # bank
    bank = 2.2 * math.sin((t - 4) * 0.9) * sm(4.5, 6, t) + 3.5 * math.exp(-((t - 11.3) / 0.6) ** 2) * -1
    if abs(bank) > 0.05:
        M = cv2.getRotationMatrix2D((W / 2, H / 2), bank, 1.06)
        arr = cv2.warpAffine(arr, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    # dive blur + haze into drive-in
    db = sm(15.3, 15.9, t)
    if db > 0:
        arr = cv2.GaussianBlur(arr, (0, 0), (0.5 + 10 * db) * S)
    hz = sm(15.55, 16.0, t)
    arr = arr * (1 - hz) + hz * np.array([0.78, 0.86, 1.0])
    arr = arr * sm(0.0, 1.2, t)
    # filmic tone
    arr = 1 - np.exp(-arr * 1.6) * 1.0
    arr = arr / (1 - math.exp(-1.6))
    return (np.clip(arr, 0, 1) * 255).astype(np.uint8)

if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for s in sys.argv[2].split(","):
            f = frame(int(float(s) * FPS))
            Image.fromarray(f).save(f"/home/claude/intro/v5_{s}.jpg", quality=90)
        sys.exit()
    a, b, name = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx265", "-crf", "16", "-preset", "fast", "-pix_fmt", "yuv420p10le", "-tag:v", "hvc1", "-x265-params", "log-level=error", name], stdin=subprocess.PIPE)
    for i in range(a, b):
        p.stdin.write(frame(i).tobytes())
    p.stdin.close(); p.wait(); print("done", name, p.returncode)
