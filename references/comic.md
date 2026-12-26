# Comic style (full comic videos, when asked)

Liked on 25 December 2026. On 26 December the person chose "classic videos with comic thumbnails for now", so use a full comic video only when they ask, and the thumbnail section below for every video. `examples/live-announcement-comic/` is a complete video in this style.

## The look
- **Colours:** khaki #b3a87f, black #0a0b0e, wall white #ecefe8, for videos, thumbnails and banners. They come from a photo of the person's two caps on a wall; on 26 December 2026 they became the default ("use the new colors for this thumbnail and for the future"). Never plain white or cream in their place. Things with a real colour, such as a LIVE ring or a flag, may keep it. The earlier aqua #67fff0 is DATAIDEA's colour: only when asked, and never with that website's design.
- **Two halves:** comic dots above a slanted black line, the real room below it. The head pops up over the line.
- **Captions are speech bubbles**, white with a thick black outline, pointing at whoever is speaking. Words appear as they are said. Key words are in DM Serif Text italic.
- **The background follows the meaning:** khaki normally, black for night or a serious line, wall white for a fresh thought, a big question or a vote. On black, a soft khaki glow behind the head keeps dark hair visible. Change it with the topic, not on every line.
- **Big comic letters** (`letters()`): once or twice per video at most. They were liked, "but let's not use them a lot".
- **No star shapes** behind words. That was turned down.
- The one fact to remember (a time, a price) is the biggest thing on screen.
- Serious subjects: no jokes, no comic letters.
- Keep minimal in spirit: one idea on screen at a time.

## Steps that differ from SKILL.md
1. `plan.json`: aim for the hair to start near y 770. For the usual recording with bars: `"crop":[1080,1686,0,113],"top":234`. Add `"hold":0.9` so the end card can be read.
2. Storyboard: `python3 comic.py frames 1 3.5,5.1,...` makes the pictures, then adapt `examples/live-announcement-comic/board.py`. Stop and wait for approval.
3. `video.py` starts with `from comickit import *`. Give every scene its background with `bg()`.
4. After `video.py`, run `python3 comic.py`, then `prev.sh`, `render.sh` and `check.py` as usual. The first run cuts out the head and is slow (about 5 seconds per second of video); later runs reuse it. After running `base.py` again, delete `seg/plain.mov` and `seg/m*.mov` first.

## Things that went wrong before
- **Cutting out the whole person fails** when a dark jacket meets a dark chair: half the body vanishes. Only the head goes above the line; the rest stays in the room.
- **A monitor corner or shelf next to the hair** sticks to the cutout as a small bump. Tilt or move the line (`LINE[:]=[left,right]` in `video.py`) until the object is below it. Check the hair edge in many frames, on all three backgrounds.
- **A see-through head** means the mask lost its full range: keep `format=gray` around the `lut` in `comic.py`.
- Keep stickers and boxes off faces, and bubbles above the hair.

## Two people
`examples/comic-two-people/` shows a split-screen talk: the guest cut out on dots above, the host in the room below, bubbles on the line pointing up or down. A cutout needs a plain background behind the guest; test a few seconds of moving video before building the rest. Label an AI guest as an AI. If the guest's app floats a mark over the picture ("AI", a logo), keep it visible, and check every place it crosses the guest's outline: the cutout tool bites a piece out there, which shows most on wall white.

## Thumbnail
`thumb.py make` builds it; `examples/comic-thumbnail/mk.py` shows one with a drawing. Khaki dots, the title inside a big speech bubble (line 1 in DM Sans capitals, line 2 in DM Serif Text italic), faces clear. One small drawing that tells the joke or the problem (a browser window with the cursor on the ×, a "no eating" sign, a stuck loading bar) beats more words. No star. Same safe area as in `thumbnail.md`.
