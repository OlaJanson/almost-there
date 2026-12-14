#!/usr/bin/env python3
"""Clean up a recorded talk: remove retakes and long pauses. Everything runs locally.

  python3 klipp_video.py analyze VIDEO   -> "<name> - arbete/" with transcript.txt, words.txt, silences.json, retakes.json
  python3 klipp_video.py cut VIDEO       -> reads retakes.json, writes "<name> - klippt.mp4" next to the original
  python3 klipp_video.py verify VIDEO    -> re-transcribes the cut file and lists words that differ from the original

The original video is never modified.
"""
import difflib
import json
import os
import re
import shutil
import subprocess
import sys
import wave
from pathlib import Path

KEEP_PAUSE = 0.4  # seconds of silence left where a long pause was
MIN_PAUSE = 0.5  # silences shorter than this are left alone
NOISE = "-35dB"  # silence threshold for ffmpeg silencedetect
MODEL = os.environ.get("WHISPER_MODEL", "medium")

if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
    # No Homebrew ffmpeg: fall back to the static-ffmpeg package (downloads ffmpeg + ffprobe once).
    import static_ffmpeg

    static_ffmpeg.add_paths()


def run(cmd):
    subprocess.run(cmd, check=True)


def probe(video, entry, stream=True):
    args = ["ffprobe", "-v", "error"]
    args += ["-select_streams", "v:0", "-show_entries", f"stream={entry}"] if stream else ["-show_entries", f"format={entry}"]
    out = subprocess.run(args + ["-of", "csv=p=0", str(video)], capture_output=True, text=True, check=True)
    return out.stdout.strip().split("\n")[0].strip(",")


def workdir(video):
    d = video.parent / f"{video.stem} - arbete"
    d.mkdir(exist_ok=True)
    return d


def out_path(video):
    return video.parent / f"{video.stem} - klippt.mp4"


def to_wav(video, wav):
    run(["ffmpeg", "-v", "error", "-y", "-i", str(video), "-vn", "-ac", "1", "-ar", "16000", "-c:a", "pcm_s16le", str(wav)])


def transcribe(wav):
    import numpy as np
    from faster_whisper import WhisperModel

    with wave.open(str(wav)) as w:
        audio = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    model = WhisperModel(MODEL, device="cpu", compute_type="int8", cpu_threads=os.cpu_count() or 4)
    segments, info = model.transcribe(
        audio,
        word_timestamps=True,
        vad_filter=False,  # keep false starts visible
        condition_on_previous_text=False,  # less smoothing of retakes
        initial_prompt="Um, uh, so, eh, I mean, sorry, let me take that again.",
    )
    words, lines = [], []
    for s in segments:
        lines.append(f"[{mmss(s.start)}] {s.text.strip()}")
        print(lines[-1], flush=True)
        for w in s.words or []:
            words.append({"w": w.word.strip(), "s": round(w.start, 2), "e": round(w.end, 2)})
    return info.language, words, lines


def silences(video):
    r = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-i", str(video), "-vn",
         "-af", f"silencedetect=noise={NOISE}:d={MIN_PAUSE}", "-f", "null", "-"],
        capture_output=True, text=True,
    )
    found, start = [], None
    for line in r.stderr.splitlines():
        m = re.search(r"silence_start: ([\d.]+)", line)
        if m:
            start = float(m.group(1))
        m = re.search(r"silence_end: ([\d.]+)", line)
        if m and start is not None:
            found.append((start, float(m.group(1))))
            start = None
    return found


def mmss(t):
    return f"{int(t // 60)}:{t % 60:05.2f}"


def analyze(video):
    d = workdir(video)
    wav = d / "audio.wav"
    to_wav(video, wav)
    lang, words, lines = transcribe(wav)
    wav.unlink()
    (d / "words.json").write_text(json.dumps({"language": lang, "words": words}, ensure_ascii=False))
    (d / "transcript.txt").write_text("\n".join(lines) + "\n")
    (d / "words.txt").write_text("".join(f"{w['s']:8.2f} {w['e']:8.2f}  {w['w']}\n" for w in words))
    sil = silences(video)
    (d / "silences.json").write_text(json.dumps(sil))
    cfg = d / "retakes.json"
    if not cfg.exists() and words:
        dur = float(probe(video, "duration", stream=False))
        cfg.write_text(json.dumps({
            "start": max(0.0, round(words[0]["s"] - 0.3, 2)),
            "end": min(dur, round(words[-1]["e"] + 1.0, 2)),
            "retakes": [],
        }, indent=2) + "\n")
    print(f"\nlanguage={lang}, {len(words)} words, {len(sil)} pauses, {sum(b - a for a, b in sil):.0f} s of silence")
    print(f"work dir: {d}")


def keep_segments(video):
    d = workdir(video)
    cfg = json.loads((d / "retakes.json").read_text())
    rate = probe(video, "r_frame_rate")
    num, den = rate.split("/")
    fps = float(num) / float(den)
    start, end = cfg["start"], cfg["end"]
    cuts = [(r["from"], r["to"]) for r in cfg["retakes"]]
    for a, b in json.loads((d / "silences.json").read_text()):
        if b - a > KEEP_PAUSE + 0.1:
            cuts.append((a + KEEP_PAUSE / 2, b - KEEP_PAUSE / 2))
    cuts = sorted((max(a, start), min(b, end)) for a, b in cuts if b > start and a < end)
    keep, t = [], start
    for a, b in cuts:
        if a > t:
            keep.append((t, a))
        t = max(t, b)
    keep.append((t, end))
    snap = lambda x: round(x * fps) / fps  # cut on frame boundaries so audio and video stay in sync
    keep = [(snap(a), snap(b)) for a, b in keep]
    return [(a, b) for a, b in keep if b - a >= 1 / fps], rate, cfg


def cut(video):
    d = workdir(video)
    keep, rate, cfg = keep_segments(video)
    total = sum(b - a for a, b in keep)
    print(f"{len(cfg['retakes'])} retakes, {len(keep)} segments, new length {mmss(total)}")
    # One ffmpeg select expression with hundreds of ranges runs out of memory, so render parts and concat.
    parts = d / "parts"
    parts.mkdir(exist_ok=True)
    lst = []
    for i, (a, b) in enumerate(keep):
        p = parts / f"p{i:04d}.mkv"
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.4f}", "-i", str(video), "-t", f"{b - a:.4f}",
             "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-r", rate, "-pix_fmt", "yuv420p",
             "-c:a", "pcm_s16le", str(p)])
        lst.append(f"file '{p.as_posix()}'")
        print(f"\r{i + 1}/{len(keep)}", end="", flush=True)
    print()
    (d / "parts.txt").write_text("\n".join(lst) + "\n")
    out = out_path(video)
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(d / "parts.txt"),
         "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(out)])
    shutil.rmtree(parts)
    print(f"done: {out}")


def verify(video):
    d = workdir(video)
    out = out_path(video)
    cfg = json.loads((d / "retakes.json").read_text())
    orig = json.loads((d / "words.json").read_text())["words"]
    orig = [w for w in orig if cfg["start"] - 0.5 <= w["s"] < cfg["end"]
            and not any(r["from"] <= w["s"] < r["to"] for r in cfg["retakes"])]
    wav = d / "check.wav"
    to_wav(out, wav)
    _, new, _ = transcribe(wav)
    wav.unlink()
    norm = lambda w: re.sub(r"[^\w']", "", w.lower())
    a = [norm(w["w"]) for w in orig]
    b = [norm(w["w"]) for w in new]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    print(f"\noriginal (minus retakes): {len(a)} words, cut version: {len(b)} words, similarity {sm.ratio():.3f}")
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op != "equal":
            t = orig[min(i1, len(orig) - 1)]["s"]
            print(f"{op:8s} near {mmss(t)} (original time)  original: {' '.join(a[i1:i2])!r}  cut: {' '.join(b[j1:j2])!r}")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("analyze", "cut", "verify"):
        sys.exit(__doc__)
    v = Path(sys.argv[2]).expanduser().resolve()
    if not v.exists():
        sys.exit(f"no such file: {v}")
    {"analyze": analyze, "cut": cut, "verify": verify}[sys.argv[1]](v)
