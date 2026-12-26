"""Mistura efeitos sonoros do usuário por cima de um áudio pronto.

    python efeitos.py <lista.json> <entrada.wav> <saida.wav>

lista.json: [{"som": "alerta", "em": 46.7, "db": -10, "corta": 1.5}, ...]
"em" = segundo do vídeo em que o ponto mais forte do som deve bater; "db" = volume em relação ao trecho mais alto da
entrada; "corta" (opcional) = some aos poucos até esse tempo depois do ponto forte. Sons: bounce/clips/_sons/efeitos/.
"""
import json
import os
import subprocess
import sys

import numpy as np
import soundfile as sf

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
SONS = os.path.join(ROOT, "bounce", "clips", "_sons", "efeitos")


def misturar(lista, x, sr):
    x = np.array(x, dtype=float)
    ch = 1 if x.ndim == 1 else x.shape[1]
    ref = np.abs(x).max()
    for e in lista:
        r = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(SONS, e["som"] + ".mp3"), "-ac", "1", "-ar", str(sr),
                            "-f", "f32le", "-"], capture_output=True, check=True)
        s = np.frombuffer(r.stdout, np.float32).astype(float)
        env = np.convolve(np.abs(s), np.ones(sr // 50) / (sr // 50), "same")        # ponto forte = energia, não um estalo
        pk = int(env.argmax())
        s = s / np.abs(s).max() * ref * 10 ** (e.get("db", -10) / 20)
        if e.get("corta"):
            n = min(len(s), pk + int(e["corta"] * sr))
            f = min(int(0.4 * sr), n)
            s = s[:n].copy()
            s[-f:] *= np.linspace(1, 0, f)
        a = int(e["em"] * sr) - pk
        if a < 0:
            s, a = s[-a:], 0
        s = s[:max(0, len(x) - a)]
        x[a:a + len(s)] += s if ch == 1 else s[:, None]
    m = np.abs(x).max()
    return x * (0.97 / m) if m > 0.97 else x


if __name__ == "__main__":
    y, sr = sf.read(sys.argv[2])
    sf.write(sys.argv[3], misturar(json.load(open(sys.argv[1], encoding="utf8")), y, sr), sr)
