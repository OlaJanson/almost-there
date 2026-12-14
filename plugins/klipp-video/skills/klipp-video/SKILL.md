---
name: klipp-video
description: Clean up a recorded talk or presentation video by removing retakes (places where the speaker restarts a sentence) and long pauses, without changing the content. Runs fully locally on the Mac. Use when the user asks to cut, clean up, shorten or tidy a recording, remove retakes, stumbles or pauses, or runs /klipp-video.
---

# klipp-video

Removes retakes and long pauses from a recorded talk (for example a Teams recording of someone presenting slides). Everything runs locally: the video never leaves the computer. The original file is never modified; the result is saved next to it as `<name> - klippt.mp4`.

The engine is `klipp_video.py` in this skill's folder. Speech is transcribed with faster-whisper (word timestamps), pauses are found with ffmpeg, and you (Claude) decide which passages are retakes.

Talk to the user in Swedish unless they write in another language. Keep messages short.

## 1. Setup (first time only)

Check what exists: `command -v uv ffmpeg ffprobe brew`.

1. **uv** (runs Python and installs packages, no admin password needed). If missing:
   `curl -LsSf https://astral.sh/uv/install.sh | sh`, then use `~/.local/bin/uv` (or open a new shell).
2. **ffmpeg**: if `brew` exists, run `brew install ffmpeg`. If there is no Homebrew, do nothing: the script then uses the `static-ffmpeg` Python package, which downloads ffmpeg on first run. Do not install Homebrew on your own, it needs the user's password.
3. Every run of the script goes through uv, which fetches Python, faster-whisper and static-ffmpeg automatically:

```bash
SKILL="<this skill's base directory, shown when the skill loads>"
uv run --python 3.12 --with faster-whisper --with static-ffmpeg python "$SKILL/klipp_video.py" <analyze|cut|verify> "<video file>"
```

The first `analyze` downloads the Whisper model (about 1.5 GB). Tell the user this before starting. Transcription takes roughly the same time as the video or less on an Apple Silicon Mac; run it in the background and give a short status when it is done.

## 2. Analyze

Run `analyze` on the video. It creates the folder `<name> - arbete/` next to the video containing:

- `transcript.txt`: sentences with timestamps (m:ss)
- `words.txt`: one word per line, `start end word`, times in seconds
- `silences.json`, `words.json`: data for the cut step
- `retakes.json`: the cut settings, which you fill in

## 3. Find the retakes

Read `transcript.txt` from start to end. A retake is where the speaker says the same thing again because the first try went wrong: a repeated phrase, a sentence that breaks off and starts over, or words like "sorry", "let me start again", "förlåt", "jag tar om".

For each retake:

- Keep the **last** (complete) version and cut the earlier attempt.
- Look up exact times in `words.txt`. `from` = start time of the first word of the abandoned attempt. `to` = start time of the first word of the version you keep.
- Add it to `retakes` in `retakes.json`: `{"from": 149.40, "to": 152.80, "said": "the Tornedalians ... (said twice)"}`.

Also check `start` and `end` in `retakes.json`. They default to just before the first word and just after the last word. Teams recordings often show a few seconds of the speaker's initials before the first slide appears; the default start cuts that away.

**Before cutting, show the user the list**: for each retake the time (m:ss), what is said and what is kept. Ask them to confirm. Do not cut anything else.

## 4. Cut

Run `cut`. It removes the retakes, shortens every pause longer than 0.5 s to 0.4 s, and cuts on frame boundaries so sound and picture stay in sync. It prints the new length.

## 5. Verify

Run `verify`. It transcribes the cut video again and compares it with the original transcript (minus the retakes). Similarity above about 0.95 is normal. The remaining differences are usually Whisper hearing names differently ("Kven"/"quen") or small words like "a"/"uh". Look for real problems: a whole word or phrase missing next to a cut point. If you find one, move that retake's `from`/`to` and run `cut` again.

Report to the user: file name, old and new length, the retakes that were removed, and anything uncertain.

## Rules

- Never modify, move or overwrite the original video.
- Do not upload the video or transcript anywhere. Everything stays on the Mac.
- Only remove retakes and long pauses. Do not cut content to reach a target length unless the user explicitly asks; if they do, suggest which parts to cut and let them decide.
- Whisper does not hear every "uh/um", so do not promise that all fillers are removed. Shortening the pauses takes care of most of them.
- The tunable values (`KEEP_PAUSE`, `MIN_PAUSE`, `NOISE`) are at the top of the script. Change them only if the user thinks the result feels rushed or too slow.

## Improving this skill

This skill is shared through https://github.com/OlaJanson/almost-there. If the user wants to change or improve it, follow the section "Ändra en skill" in that repo's INSTALLERA.md: edit in the cloned repo, show the user the change, commit and push. Never edit the installed plugin copy, it is overwritten on update.
