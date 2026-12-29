---
name: short-video-editor
description: Edit vertical short videos (TikTok, Reels, Shorts) from raw talking-head clips, screen or gaming recordings, and TikTok live recordings in Juma's approved style (natural room, big serif words, khaki and black captions, comic thumbnails) - storyboard first, then trimmed cuts, word-by-word captions, animated graphics, quiet sound effects, final checks, a thumbnail, title and caption. Use this whenever someone wants raw footage turned into a finished short, says "make the final cut", "storyboard it", "make a thumbnail", "write the title", asks for viral clips from a live or podcast, asks to trim pauses or "uh"s, or asks for subtitles on a short video, even if they don't name this skill.
---

# Short video editor

Turns raw clips into a finished 1080x1920 short, plus a thumbnail, title and caption. The scripts do the mechanical work. Your job is choosing the story, the cuts and the graphics.

`<skill>` below is this file's folder. On a new computer, run `bash <skill>/setup.sh` first: it only checks, and prints what is missing.

## The rule that matters most

**Storyboard first, then stop and wait for approval. Only then make the final cut.** The person asked for this on every video. Rendering an unapproved idea wastes their time, and changes are cheap on a storyboard. A thumbnail comes after the final cut, when they ask.

Never change or move the raw files. The build folder only links to them.

## Two styles

**The default is classic videos with comic thumbnails**, chosen on 26 December 2026 "for now". Classic: the real room, big black serif words, captions on a small black strip with khaki key words. It is what `kit.py` and `style.css` make, and `references/style.md` describes it. Small comic touches are welcome inside it: one drawing that tells the point, and speech bubbles when two people talk. The full comic video (dots, slanted line, bubbles for every caption) stays available when they ask for it: `references/comic.md`. Steps, pacing, safe areas, sound and checks are the same for both.

## Folders

In the person's video project: `raw/` (their recordings), `storyboard/<name>-storyboard.png`, `finished/<name>-final.mp4`, `finished/<name>-thumbnail.png`. Create what is missing. Build in a scratch folder outside `raw/` and `finished/`. After delivery, save `plan.json`, `video.py` and `board.py` somewhere that lasts, such as `builds/<name>/`, so changes later are quick.

## Steps

**1. Start and listen**
```
bash <skill>/scripts/new.sh <build> clip1.mp4 clip2.mp4     # then work inside <build>
bash transcribe.sh r1.mp4 t1                                # each clip: words with times
python3 spans.py                                            # finds the speech, drafts plan.json
```
Look at a few frames from each clip: black bars, where the head is, the eyes, anything private on screen. Read every transcript, then choose the order: the strongest line opens the video, one clear thread runs through it, and the ending asks viewers something. Fact-check claims made on camera, tell the person which are doubtful, and never put an unchecked number on screen as fact.

**2. Plan the cuts** in `plan.json`
- `clips`: play order. `speech` holds the spans to keep, in seconds of the raw clip. A third item `"x"` on a span means a hard cut straight into the next one, for a removed "uh". `tail` is extra time after the last word; `hold` freezes the last frame.
- `crop` `[w,h,x,y]` drops black bars. `top` moves the picture down and extends the wall above it, which makes room for graphics. For the usual recording with bars: `"crop":[1080,1688,0,112],"top":320`. Aim for the hair to start near y 740.
- `python3 base.py --cuts-only` prints the timing without rendering.

**3. Storyboard**: edit `board.py`, run `python3 board.py`, look at `sb.png`, fix it, send it. One panel per idea, with your reason and an orange note for anything they must decide or that you added yourself. Include one panel with `zones=True`. **Stop here and wait.**

**4. Build**, after approval
```
bash eyes/eyefix.sh r1.mp4 e1.mp4     # optional soft eye fix, see references/style.md
python3 base.py                       # seg/base.mov
bash transcribe.sh seg/base.mov tb    # word times on the new timeline
python3 video.py                      # captions and graphics
bash prev.sh pv.png 0.5,3,7,12        # stills: check every scene at its busiest moment
bash render.sh                        # cut.mp4
python3 check.py                      # then look at sheet.png
python3 sync.py cut.mp4               # lip sync: every line must say PASS before you deliver
```
Time every graphic from the voice with `at('word')`, never from guessed seconds, so it still fits after a cut changes. Run long jobs in the background. Copy to `finished/` only when the checks pass and you have looked at the frames.

Say plainly what you could not check. You cannot hear the video: name the joins (in seconds) that the person should listen to.

**5. Thumbnail**, **title and caption**: see `references/thumbnail.md`.

## Graphics

`kit.py` documents the caption marks and helpers. Ready-made looks in `style.css`, with finished uses in `examples/`:

| Class | For |
|---|---|
| `big()` / `.big` | one giant serif word; `slam=True` for the biggest moments only |
| `.pl` `.po` `.ch` | stacked pills, a vote with options, a 2x2 grid of topics |
| `.co` `.ac` | two cards side by side, rows with a status |
| `rank()` | a numbered card for lists and reasons |
| `.hl` + `src()` | a headline with its source |
| `.tm` | a small terminal or code |
| `.gr` `.gv` `count()` | dots out of 100, a line graph, a number counting up |
| `.bb` | chat bubbles, question and answer |
| `.lv` `.ug` `.dt` `.fo` | LIVE badge, dark label, info card, follow button (all in khaki, black and wall white; LIVE stays red) |
| `name()` | the speaker's name |

One idea on screen at a time. Some moments should have only the words, so the video can breathe.

## Read when needed

- `references/comic.md`: the full comic video, its steps and pitfalls. Read it only when they ask for a comic video.
- `references/style.md`: the classic look, sizes, sound, pacing, eye fix, gaming look. Read it before the first storyboard.
- `references/thumbnail.md`: thumbnail, title and caption.
- `references/live-clips.md`: finding and cutting clips from a TikTok live or podcast, guests, lip sync.
- `references/troubleshooting.md`: read it when something fails or looks wrong.
- `examples/live-announcement-comic/`: a complete small video in the comic style. `examples/live-announcement/`: the same video in the default classic style, the one to copy from. `examples/ai-security-scenes.py`: many more graphics.
