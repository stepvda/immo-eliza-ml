# -*- coding: utf-8 -*-
"""
Build the narrated MP4 from the rendered slide PNGs + edge-tts (Ava neural).

Pipeline per slide:  narration -> edge-tts mp3 -> loudnorm+pad wav -> image+audio segment
Then concat all segments into the final MP4 (saved into reports/).
Recipe mirrors the user's proven graph_video_work/build.py.
"""
import os, sys, subprocess, json, importlib.util, glob, re

HERE = os.path.dirname(os.path.abspath(__file__))
SLIDES = os.path.join(HERE, "render_v2", "slides")          # slide-01.png ...
WORK = os.path.join(HERE, "video_v2")
AUDIO = os.path.join(WORK, "audio")
SEGS = os.path.join(WORK, "segments")
REPORTS = "/Users/nstephane/Dev/AI_Data_Science_training/immo-eliza-ml/reports"
OUT = os.path.join(REPORTS, "Immo_Eliza_ML_Explained_v2.mp4")
SRT = os.path.join(REPORTS, "Immo_Eliza_ML_Explained_v2.srt")

VOICE = "en-US-AvaNeural"
RATE = "+6%"       # gentle lift over the ~153 wpm default -> friendly, unhurried

for d in (AUDIO, SEGS):
    os.makedirs(d, exist_ok=True)
os.makedirs(REPORTS, exist_ok=True)

# narration from deck.py
spec = importlib.util.spec_from_file_location("deck", os.path.join(HERE, "deck_v2.py"))
deck = importlib.util.module_from_spec(spec); spec.loader.exec_module(deck)
NARR = {i + 1: s["narration"] for i, s in enumerate(deck.SLIDES) if s.get("narration")}
N = len(deck.SLIDES)


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print("CMD FAILED:", " ".join(str(c) for c in cmd[:8]), "...")
        print(r.stderr[-2000:])
        sys.exit(1)
    return r


def probe_dur(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "json", path], capture_output=True, text=True)
    return float(json.loads(r.stdout)["format"]["duration"])


def vtt_to_cues(path):
    """Parse an edge-tts VTT into [(start_s, end_s, text)] cues."""
    cues = []
    if not os.path.exists(path):
        return cues
    txt = open(path, encoding="utf-8").read()
    blocks = re.split(r"\n\n+", txt)
    tc = re.compile(r"(\d\d):(\d\d):(\d\d)[.,](\d\d\d)\s*-->\s*(\d\d):(\d\d):(\d\d)[.,](\d\d\d)")
    for b in blocks:
        m = tc.search(b)
        if not m:
            continue
        g = list(map(int, m.groups()))
        start = g[0]*3600 + g[1]*60 + g[2] + g[3]/1000
        end = g[4]*3600 + g[5]*60 + g[6] + g[7]/1000
        lines = [ln for ln in b.splitlines() if ln and not tc.search(ln) and "-->" not in ln and ln.strip() != "WEBVTT"]
        text = " ".join(lines).strip()
        if text:
            cues.append((start, end, text))
    return cues


def srt_ts(t):
    h = int(t // 3600); m = int((t % 3600) // 60); s = int(t % 60); ms = int(round((t - int(t)) * 1000))
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main():
    durations = {}
    seg_files = []
    all_cues = []          # (abs_start, abs_end, text)
    cum = 0.0
    LEAD = 0.35            # adelay seconds baked into the wav (must match filter below)

    for i in range(1, N + 1):
        text = NARR.get(i, "")
        png = os.path.join(SLIDES, f"slide-{i:02d}.png")
        if not os.path.exists(png):
            print(f"  !! missing slide png {png}"); sys.exit(1)
        mp3 = os.path.join(AUDIO, f"slide-{i:02d}.mp3")
        vtt = os.path.join(AUDIO, f"slide-{i:02d}.vtt")
        wav = os.path.join(AUDIO, f"slide-{i:02d}.wav")
        seg = os.path.join(SEGS, f"seg-{i:02d}.mp4")
        with open(os.path.join(AUDIO, f"slide-{i:02d}.txt"), "w") as f:
            f.write(text)

        # 1) TTS (edge-tts neural) + word-timed subtitles
        run(["edge-tts", "--voice", VOICE, "--rate", RATE,
             "--text", text, "--write-media", mp3, "--write-subtitles", vtt])

        # 2) normalize loudness + lead/tail silence -> 48k stereo wav
        run(["ffmpeg", "-y", "-i", mp3, "-af",
             f"loudnorm=I=-16:TP=-1.5:LRA=11,adelay=delays={int(LEAD*1000)}:all=1,apad=pad_dur=0.7",
             "-ar", "48000", "-ac", "2", wav])

        # 3) image + audio -> segment (video length follows audio via -shortest)
        run(["ffmpeg", "-y", "-loop", "1", "-i", png, "-i", wav,
             "-c:v", "libx264", "-tune", "stillimage", "-pix_fmt", "yuv420p", "-r", "30",
             "-vf", "scale=1920:1080:force_original_aspect_ratio=decrease,"
                    "pad=1920:1080:(ow-iw)/2:(oh-ih)/2,setsar=1",
             "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
             "-shortest", "-fps_mode", "cfr", "-movflags", "+faststart", seg])

        d = probe_dur(seg)
        # collect subtitle cues, offset by cumulative start + lead silence
        for (cs, ce, ctext) in vtt_to_cues(vtt):
            all_cues.append((cum + LEAD + cs, cum + LEAD + ce, ctext))
        durations[i] = d
        seg_files.append(seg)
        cum += d
        print(f"slide {i:2d}: {d:6.1f}s  ({len(text.split()):3d} words)")

    # 4) concat
    listfile = os.path.join(WORK, "concat.txt")
    with open(listfile, "w") as f:
        for s in seg_files:
            f.write(f"file '{s}'\n")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", listfile,
         "-c", "copy", "-movflags", "+faststart", OUT])

    # 5) subtitles (SRT)
    if all_cues:
        with open(SRT, "w", encoding="utf-8") as f:
            for n, (cs, ce, ctext) in enumerate(all_cues, 1):
                f.write(f"{n}\n{srt_ts(cs)} --> {srt_ts(ce)}\n{ctext}\n\n")
        print("Subtitles:", SRT, f"({len(all_cues)} cues)")

    total = sum(durations.values())
    print(f"\nTOTAL: {total:.1f}s = {int(total//60)}m {int(total%60)}s")
    print("OUTPUT:", OUT)


if __name__ == "__main__":
    main()
