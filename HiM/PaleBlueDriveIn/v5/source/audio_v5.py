"""HiM Pale Blue Drive In, v5 sound. 48 kHz. Builds stereo + 5.1 stems.
Sound design after the reference films: real-object style layering, Doppler pass bys,
low end weight before the reveal, dispersive cable pings, original heroic brass, choir and anvil hit."""
import numpy as np, wave
from scipy.signal import butter, sosfilt, resample_poly

SR = 48000
DUR = 30.7
n = int(SR * DUR); t = np.arange(n) / SR
rng = np.random.default_rng(5)
noise = rng.standard_normal(n)

def sm(a, b, x):
    y = np.clip((x - a) / (b - a), 0, 1); return y * y * (3 - 2 * y)
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], btype="band", fs=SR, output="sos"), x)
def lpf(x, f, o=2): return sosfilt(butter(o, f, btype="low", fs=SR, output="sos"), x)
def hpf(x, f, o=2): return sosfilt(butter(o, f, btype="high", fs=SR, output="sos"), x)
def ph(freq):  # phase from instantaneous frequency array
    return 2 * np.pi * np.cumsum(freq) / SR

# buses: music (stereo, wide), fx with position (x: -1..1 left/right, y: 1 front .. -1 rear), sub
MUS = np.zeros((n, 2)); FX = np.zeros((n, 6)); SUB = np.zeros(n)
def fx(sig, x=0.0, y=1.0, g=1.0):
    """place a mono signal; x,y may be arrays (moving source)"""
    x = np.broadcast_to(np.asarray(x, float), sig.shape); y = np.broadcast_to(np.asarray(y, float), sig.shape)
    l = np.sqrt((1 - x) / 2); r = np.sqrt((1 + x) / 2)
    f = np.sqrt((1 + y) / 2); b = np.sqrt((1 - y) / 2)
    s = sig * g
    FX[:, 0] += s * l * f; FX[:, 1] += s * r * f
    FX[:, 2] += s * f * (1 - np.abs(x)) * 0.25
    FX[:, 4] += s * l * b; FX[:, 5] += s * r * b
def mus(sig, pan=0.0, g=1.0):
    MUS[:, 0] += sig * g * np.sqrt((1 - pan) / 2) * 1.414; MUS[:, 1] += sig * g * np.sqrt((1 + pan) / 2) * 1.414

# ------------------------------------------------------------------ SPACE ACT 0 to 16
# Voyager: lonely carrier hum and telemetry chirps (signature sound for the probe)
hum = (np.sin(2 * np.pi * 59.6 * t) + 0.4 * np.sin(2 * np.pi * 119.2 * t) + 0.15 * np.sin(2 * np.pi * 178.8 * t))
fx(hum * sm(0.2, 1.2, t) * (1 - sm(3.6, 4.6, t)) * 0.05, 0.3, 1)
for k in range(14):
    tb = 0.8 + k * 0.19 + rng.random() * 0.05
    if k % 5 == 4: continue
    e = np.exp(-np.maximum(t - tb, 0) * 40) * (t >= tb) * (t < tb + 0.12)
    f0 = [1320, 1760, 1480, 1975][k % 4]
    fx(np.sin(2 * np.pi * f0 * t) * e * 0.05 * (1 - sm(2.8, 3.4, t)), 0.35, 1)
# deep space tone + score pad (D)
mus(np.sin(2 * np.pi * 36.7 * t) * sm(0.3, 1.5, t) * (1 - sm(15.5, 16.3, t)) * 0.25)
pad = np.zeros(n)
for f in [73.4, 110, 146.8, 220, 293.7, 329.6]:
    pad += np.sin(2 * np.pi * f * t + 0.5 * np.sin(2 * np.pi * 0.11 * t + f)) + 0.45 * np.sin(2 * np.pi * f * 1.003 * t)
padL = lpf(pad, 1400) / 8
mus(padL * (0.05 + 0.55 * sm(2.0, 13.5, t)) * (1 - sm(15.6, 16.4, t)) * 0.6, -0.3)
mus(lpf(np.roll(pad, 900), 1400) / 8 * (0.05 + 0.55 * sm(2.0, 13.5, t)) * (1 - sm(15.6, 16.4, t)) * 0.6, 0.3)
# heliopause: shimmer and a soft wall of particles moving front to back
sh = sum(np.sin(2 * np.pi * f * t + rng.random() * 6) for f in [1760, 2217, 2637, 3520, 4186])
mus(sh / 5 * np.exp(-((t - 4.3) / 0.5) ** 2) * 0.10)
hp_y = 1 - 2 * sm(3.8, 5.0, t)
fx(bp(noise, 500, 4000) * np.exp(-((t - 4.3) / 0.55) ** 2) * 0.22, 0.0, hp_y)

# Doppler pass by: tonal core (body), filtered air (detail), sub thump (weight). Moves front to rear.
def passby(tc, w, f0, g, side, sub=0.0, ring=False):
    a = np.tanh((t - tc) / w)
    env = np.exp(-((t - tc) / (w * 1.6)) ** 2)
    f = f0 * (1 - 0.22 * a)                      # pitch falls through the pass
    core = (np.sin(ph(f)) + 0.5 * np.sin(ph(f * 2.01)) + 0.25 * np.sin(ph(f * 3.02)))
    air = bp(noise, 250, 3500) * (0.6 + 0.4 * env)
    sig = (core * 0.35 + air) * env * g
    x = side * (0.25 + 0.75 * np.abs(a)); y = -a
    fx(sig, x, y)
    if sub:
        SUB[:] += np.sin(ph(32 + 14 * np.exp(-np.maximum(t - tc + 0.25, 0) * 3))) * np.exp(-((t - tc + 0.05) / 0.35) ** 2) * sub
passby(4.15, 0.45, 70, 0.30, 1)                      # Voyager past camera
passby(6.55, 0.35, 95, 0.25, -1)                     # Pluto
passby(6.62, 0.30, 130, 0.18, 1)                     # Charon
passby(8.15, 0.40, 62, 0.40, 1, sub=0.5)             # Neptune
passby(8.0, 0.25, 150, 0.15, -1)                     # Triton
passby(9.45, 0.40, 58, 0.45, -1, sub=0.6)            # Uranus
passby(11.45, 0.55, 44, 0.75, 0, sub=1.0)            # Saturn, the big one
passby(12.55, 0.30, 140, 0.15, -1)                   # Io
passby(12.75, 0.45, 48, 0.65, 1, sub=0.9)            # Jupiter
passby(14.05, 0.35, 85, 0.35, -1, sub=0.3)           # Mars
# Kuiper ice ticks and asteroid rocks (small Foley like hits flying past)
for tb in np.concatenate([4.8 + rng.random(18) * 1.3, 12.45 + rng.random(26) * 0.9]):
    e = np.exp(-np.maximum(t - tb, 0) * 55) * (t >= tb) * (t < tb + 0.2)
    rock = tb > 10
    sig = (bp(noise, 300, 1800) * 1.4 if rock else hpf(noise, 2500)) * e * (0.22 if rock else 0.16)
    fx(sig, rng.random() * 1.8 - 0.9, rng.random() * 2 - 1)
# Saturn rings: dispersive cable pings (the guy wire idea), fast falling chirps, plus ring hiss
for tb in 11.15 + rng.random(28) * 0.75:
    d = 0.09 + rng.random() * 0.06
    m = (t >= tb) & (t < tb + d)
    tt = np.where(m, t - tb, 0)
    fr = 5200 * np.exp(-tt / d * 3.2) + 280
    s = np.sin(ph(fr * m)) * np.exp(-tt / d * 2.5) * m
    fx(s * 0.10, rng.random() * 1.6 - 0.8, rng.random() * 2 - 1)
fx(hpf(noise, 5000) * np.exp(-((t - 11.5) / 0.35) ** 2) * 0.25, 0, 0)
# Earthrise: original heroic horn line over the awe chord (D major, rising fifth, lift to E, home)
def brass(freq, t0, dur, g=1.0, bright=1.0, voices=4):
    out = np.zeros(n)
    m = (t >= t0) & (t < t0 + dur + 0.6)
    tt = np.where(m, t - t0, 0)
    att = np.clip(tt / 0.12, 0, 1); rel = np.clip((t0 + dur + 0.6 - t) / 0.6, 0, 1)
    swell = att * rel * (0.85 + 0.15 * np.sin(2 * np.pi * 5.2 * tt) * np.clip(tt - 0.3, 0, 1))
    for v in range(voices):
        det = 1 + (v - (voices - 1) / 2) * 0.0035
        ff = freq * det * (1 + 0.002 * np.sin(2 * np.pi * (4.8 + v * 0.3) * tt))
        p = np.cumsum(ff * m) / SR
        saw = 2 * (p % 1.0) - 1
        out += saw * m
    cut = 600 + 2600 * bright
    return lpf(out / voices * swell, cut, 2) * g
aw = np.zeros(n)
for f in [146.8, 185, 220, 293.7, 370, 440]:
    aw += np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * f * 2 * t)
mus(aw / 8 * sm(13.9, 14.7, t) * (1 - sm(15.4, 16.2, t)) * 0.45)
mel = [(293.7, 14.25, 0.45), (440, 14.7, 0.5), (392, 15.2, 0.2), (440, 15.4, 0.25), (587.3, 15.65, 0.5)]
for f, t0, d in mel:
    mus(brass(f, t0, d, 0.20, 0.5) * (1 - sm(16.0, 16.6, t)), -0.15)
# atmospheric dive: roar that moves overhead and rushes back
dv = sm(14.9, 15.9, t) ** 2 * (1 - sm(15.95, 16.5, t))
fx(bp(noise, 80, 2200) * dv * 0.75, 0, 1 - 1.5 * sm(15.2, 16.2, t))
SUB[:] += lpf(noise, 70) * dv * 1.6

# ------------------------------------------------------------------ DRIVE IN 16 to 25.05 (v3 mix, re-timed)
w = wave.open("/home/claude/intro/audio_v3b.wav")
v3 = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2).astype(np.float64) / 32767
v3 = resample_poly(v3, 160, 147, axis=0)
tail = v3[int(15.3 * SR):]
DI = np.zeros((n, 2))
k0 = int(16.0 * SR); L = min(len(tail), n - k0)
DI[k0:k0 + L] = tail[:L]
DI *= np.clip((t - 16.0) / 0.4, 0, 1)[:, None]
DI *= (1 - sm(24.98, 25.05, t))[:, None]          # end before the silence gate, the old slam is replaced
DI *= 4.2
# ------------------------------------------------------------------ THE SLAM 25.6 (silence gate 25.05 to 25.6)
T0 = 25.6
on = t >= T0; tt = np.maximum(t - T0, 0)
# anvil: struck metal, inharmonic partials (Conan weight)
anv = sum(np.sin(2 * np.pi * f * tt) * np.exp(-tt * d) for f, d in [(392, 3), (1037, 5), (1618, 6), (2611, 9), (3720, 12)]) * on
fx(anv * 0.18, 0, 1)
fx(hpf(noise, 3500) * np.exp(-tt * 3.5) * on * 0.35, 0, 0.2)                 # crash and air
SUB[:] += np.sin(ph(np.where(on, 30 + 25 * np.exp(-tt * 4), 30))) * np.exp(-tt * 0.9) * on * 1.3   # sub drop
# braam: low brass cluster through saturation (Dune / Matrix weight)
br = sum(brass(f, T0, 2.6, 1.0, 0.25, 6) for f in [36.7, 55, 73.4, 110, 146.8])
br = np.tanh(br * 3.5) * 0.35 * (1 - sm(27.6, 29.2, t))
mus(br)
# heroic fanfare (original): D major chord stab then lift to E major on the title, home to D
fan1 = [(293.7, 0), (370, 0), (440, 0), (587.3, 0)]
for f, _ in fan1:
    mus(brass(f, T0 + 0.02, 0.9, 0.16, 0.9), -0.2 if f < 400 else 0.2)
mus(brass(587.3, T0 + 1.05, 0.25, 0.20, 1.0), 0.1)
mus(brass(880, T0 + 1.3, 0.9, 0.18, 1.0), 0.1)
TT = 27.2   # title hit
for f in [329.6, 415.3, 493.9, 659.3]:
    mus(brass(f, TT, 0.7, 0.17, 1.0), -0.2 if f < 450 else 0.2)
for f in [293.7, 370, 440, 587.3, 740]:
    mus(brass(f, TT + 0.8, 1.9, 0.15, 0.8), -0.2 if f < 450 else 0.2)
# choir "ah" (formant filtered voices), Poledouris scale
ch = np.zeros(n)
for f in [146.8, 220, 293.7, 370, 440]:
    for v in range(3):
        ff = f * (1 + (v - 1) * 0.004)
        p = ph(ff * (1 + 0.003 * np.sin(2 * np.pi * 5 * t + v)))
        ch += sum(np.sin(p * h) / h for h in range(1, 9))
ch = bp(ch, 500, 1300) * 0.6 + bp(ch, 2200, 3000) * 0.25
mus(ch / 15 * on * sm(T0, T0 + 0.25, t) * (1 - sm(28.4, 30.0, t)) * 0.6)
# timpani on the title and a soft tail
def timp(t0, f, g):
    m = t >= t0; u = np.maximum(t - t0, 0)
    return (np.sin(2 * np.pi * f * u) + 0.5 * np.sin(2 * np.pi * f * 1.5 * u)) * np.exp(-u * 2.2) * m * g
mus(timp(TT, 73.4, 0.6) + timp(TT + 0.8, 55, 0.5))
SUB[:] += timp(TT, 36.7, 0.7)
# presents chime 26.4
tc = np.maximum(t - 26.4, 0)
mus(sum(np.sin(2 * np.pi * f * tc) * np.exp(-tc * 1.6) for f in [587.3, 880, 1174.7]) * (t >= 26.4) * 0.07)

# ------------------------------------------------------------------ reverb, master
ir_n = int(SR * 3.2)
ir = rng.standard_normal(ir_n) * np.exp(-np.arange(ir_n) / SR * 1.8); ir /= np.sqrt((ir ** 2).sum())
def conv(x):
    Nf = 1 << int(np.ceil(np.log2(len(x) + ir_n)))
    return np.fft.irfft(np.fft.rfft(x, Nf) * np.fft.rfft(ir, Nf), Nf)[:len(x)]
for c in range(2):
    MUS[:, c] += 0.35 * conv(MUS[:, c])
for c in [0, 1, 4, 5]:
    FX[:, c] += 0.25 * conv(FX[:, c])
SUB = lpf(SUB, 120, 4)
spc = 1 - 0.32 * (1 - sm(15.6, 16.2, t))   # space act sits 3 dB under the slam
MUS *= spc[:, None]; FX *= spc[:, None]
gate = 1 - ((t >= 25.05) & (t < T0))
fade = sm(0, 0.6, t) * (1 - sm(29.6, 30.7, t)) * gate

# stereo fold
ST = np.zeros((n, 2))
ST += MUS + DI
ST[:, 0] += FX[:, 0] + FX[:, 4] * 0.8 + FX[:, 2] * 0.7
ST[:, 1] += FX[:, 1] + FX[:, 5] * 0.8 + FX[:, 2] * 0.7
ST += (SUB * 0.7)[:, None]
ST *= fade[:, None]
# 5.1: FL FR FC LFE BL BR
S51 = np.zeros((n, 6))
S51[:, 0] = MUS[:, 0] + DI[:, 0] + FX[:, 0]
S51[:, 1] = MUS[:, 1] + DI[:, 1] + FX[:, 1]
S51[:, 2] = FX[:, 2] + 0.2 * (MUS[:, 0] + MUS[:, 1])
S51[:, 3] = SUB * 0.9
S51[:, 4] = FX[:, 4] + 0.35 * conv(MUS[:, 0]) + 0.25 * DI[:, 0]
S51[:, 5] = FX[:, 5] + 0.35 * conv(MUS[:, 1]) + 0.25 * DI[:, 1]
S51 *= fade[:, None]
pk = max(np.abs(ST).max(), np.abs(S51).max())
def wav(path, x):
    x = np.clip(x / pk * 0.89, -1, 1)
    with wave.open(path, "wb") as o:
        o.setnchannels(x.shape[1]); o.setsampwidth(3); o.setframerate(SR)
        i = (x * 8388607).astype(np.int32)
        b = np.zeros((i.size, 3), np.uint8); f = i.reshape(-1)
        b[:, 0] = f & 255; b[:, 1] = (f >> 8) & 255; b[:, 2] = (f >> 16) & 255
        o.writeframes(b.tobytes())
wav("/home/claude/intro/mix_v5_stereo.wav", ST)
wav("/home/claude/intro/mix_v5_51.wav", S51)
# stems for the record
wav("/home/claude/intro/stem_v5_music.wav", MUS * fade[:, None])
wav("/home/claude/intro/stem_v5_fx.wav", np.stack([FX[:, 0] + FX[:, 4], FX[:, 1] + FX[:, 5]], 1) * fade[:, None])
print("ok")
