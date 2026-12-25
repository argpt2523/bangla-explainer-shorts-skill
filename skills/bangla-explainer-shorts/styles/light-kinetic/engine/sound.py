"""Mix (time, sound name, gain dB) cues into one stereo wav."""
import os, random, subprocess, wave
import numpy as np


def mix(cues, dur, sfx_dir, out):
    sr = 48000
    lib = {os.path.splitext(f)[0]: os.path.join(r, f) for r, _, fs in os.walk(sfx_dir) for f in fs if f.endswith('.wav')}
    track = np.zeros((int(dur * sr) + sr, 2), np.float32)
    rnd = random.Random(1)
    unknown = sorted({c[1] for c in cues if c[1] not in lib})
    if unknown:
        raise SystemExit(f"not in the six bundled packs: {', '.join(unknown)}. Use a file name from {sfx_dir}, or ask the user for another zip.")
    for at, name, gain in cues:
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', lib[name], '-f', 'f32le', '-ac', '2', '-ar', str(sr), '-'], capture_output=True, check=True).stdout
        a = np.frombuffer(raw, np.float32).reshape(-1, 2)
        if name.startswith('keypress'):
            rate = rnd.uniform(.94, 1.07)
            idx = np.arange(0, len(a) - 1, rate)
            a = np.stack([np.interp(idx, np.arange(len(a)), a[:, c]) for c in (0, 1)], 1)
        peak = np.abs(a).max() or 1
        a = a / peak * 10 ** ((gain + rnd.uniform(-1, 1)) / 20)
        i = max(0, int(at * sr))
        a = a[:len(track) - i]
        track[i:i + len(a)] += a
    track = np.clip(track[:int(dur * sr)] / max(1.0, np.abs(track).max() / 0.89), -1, 1)
    with wave.open(out, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((track * 32767).astype(np.int16).tobytes())
