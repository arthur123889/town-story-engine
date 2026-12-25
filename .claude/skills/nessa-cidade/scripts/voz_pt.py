"""Brazilian Portuguese narration for a clip, with word timings.

    python .claude/skills/nessa-cidade/scripts/voz_pt.py <name> [--target 45] [--genero m|f]
           [--provider edge|kokoro|elevenlabs] [--voice ID] [--speed 1.1]

The normal `voice` command aligns words with an English model. Here each sentence is voiced on its own instead, so
every sentence start is exact; words inside a sentence are spaced by their length.
Reads bounce/clips/<name>/script.txt; writes audio/vo.wav (48 kHz mono) and timings.json.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile

import numpy as np
import soundfile as sf

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * 4))
sys.path[:0] = [ROOT, os.path.join(ROOT, "audio_tools")]
import make_voice as MV  # noqa: E402
import settings  # noqa: E402

SR = 48000
GAP = 0.14            # silence between sentences, seconds
VOICES = {"edge": {"m": "pt-BR-AntonioNeural", "f": "pt-BR-FranciscaNeural"},
          "kokoro": {"m": "pm_alex", "f": "pf_dora"}}
_kokoro = None


def kokoro(text, voice, speed, out_dir):
    global _kokoro
    if _kokoro is None:
        from kokoro_onnx import Kokoro
        MV.kokoro_download()
        _kokoro = Kokoro(*[os.path.join(MV.KOKORO_DIR, f) for f in MV.KOKORO_FILES])
    samples, sr = _kokoro.create(text, voice=voice, speed=speed, lang="pt-br")
    path = os.path.join(out_dir, "vo_raw.wav")
    sf.write(path, np.asarray(samples, dtype=np.float32), sr)
    return path


def ffmpeg(src, dst, *filters):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, *filters, "-ar", str(SR), "-ac", "1", dst], check=True)


def trimmed(path, tmp):
    """Audio at 48 kHz without the silence before and after the speech."""
    wav = os.path.join(tmp, "s.wav")
    ffmpeg(path, wav)
    a = sf.read(wav, dtype="float32")[0]
    loud = np.flatnonzero(np.abs(a) > 0.01 * max(1e-6, np.abs(a).max()))
    if not len(loud):
        raise RuntimeError("the voice came back silent")
    pad = int(0.02 * SR)
    return a[max(0, loud[0] - pad):loud[-1] + pad]


def sentences(words):
    """Group the script's words into sentences; a group always holds something that can be spoken."""
    out, cur = [], []
    for w in words:
        cur.append(w)
        if re.search(r"[.!?…][\"'”’»)]*$", w) and any(re.search(r"\w", x) for x in cur):
            out.append(cur)
            cur = []
    if cur and any(re.search(r"\w", x) for x in cur):
        out.append(cur)
    elif cur and out:
        out[-1] += cur
    return out


def narrate(groups, provider, voice, speed):
    say = kokoro if provider == "kokoro" else MV.PROVIDERS[provider]
    with tempfile.TemporaryDirectory() as tmp:
        return [trimmed(say(" ".join(g), voice, speed, tmp), tmp) for g in groups]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("name")
    ap.add_argument("--target", type=float, help="wanted length in seconds (speeds up to 1.25x at most)")
    ap.add_argument("--genero", choices=["m", "f"], default="m")
    ap.add_argument("--provider", choices=["edge", "kokoro", "elevenlabs"])
    ap.add_argument("--voice")
    ap.add_argument("--speed", type=float)
    a = ap.parse_args()

    clip = os.path.join(ROOT, "bounce", "clips", a.name)
    script = os.path.join(clip, "script.txt")
    if not os.path.exists(script):
        sys.exit("no script.txt in %s: run  python make_video.py new %s --text \"...\"  first" % (clip, a.name))
    words = open(script, encoding="utf8").read().split()
    groups = sentences(words)
    if not groups:
        sys.exit("script.txt is empty")

    cfg = settings.load()["voice"]
    first = a.provider or cfg.get("provider", "edge")
    speed = a.speed or float(cfg.get("speed", 1.1))
    for p in [first] + [p for p in ("edge", "kokoro") if p != first]:
        voice = (a.voice if p == first else None) or (
            VOICES[p][a.genero] if p in VOICES else cfg.get(p + "_voice") or MV.DEFAULT_VOICE[p])
        try:
            parts = narrate(groups, p, voice, speed)
            break
        except Exception as e:  # noqa: BLE001  (try the next free voice, for the whole script)
            print("the %s voice did not work: %s" % (p, e))
    else:
        sys.exit("No voice could be made.")

    gap = np.zeros(int(GAP * SR), np.float32)
    total = (sum(map(len, parts)) + len(gap) * (len(parts) - 1)) / SR
    tempo = min(1.25, max(1.0, total / a.target)) if a.target else 1.0
    times, t = [], 0.0
    for g, part in zip(groups, parts):
        weight = [len(re.sub(r"\W", "", w)) + (2 if re.search(r"[,;:]", w) else 1) for w in g]
        edges = t + np.cumsum([0] + weight) / sum(weight) * (len(part) / SR)
        times += [[round(s / tempo, 3), round(e / tempo, 3)] for s, e in zip(edges, edges[1:])]
        t += len(part) / SR + GAP
    audio = np.concatenate([x for part in parts for x in (part, gap)][:-1])

    adir = os.path.join(clip, "audio")
    os.makedirs(adir, exist_ok=True)
    out = os.path.join(adir, "vo.wav")
    with tempfile.TemporaryDirectory() as tmp:
        raw = os.path.join(tmp, "all.wav")
        sf.write(raw, audio, SR)
        ffmpeg(raw, out, "-filter:a", "atempo=%.4f" % tempo)
    dur = round(sf.info(out).duration, 3)
    with open(os.path.join(clip, "timings.json"), "w", encoding="utf8") as f:
        json.dump(dict(words=words, times=times, duration=dur), f, indent=0)
    print("voice: %s (%s)  %d sentences  %d words  %.1fs  (%.2fx, %.1f words/s)" % (
        p, voice, len(groups), len(words), dur, tempo, len(words) / dur))
    if a.target and dur > a.target * 1.1:
        print("WARNING: longer than the %.0fs asked for: shorten the script" % a.target)


if __name__ == "__main__":
    main()
