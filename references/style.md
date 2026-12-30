# The classic style, and rules for every video

This is the default look for videos; thumbnails are comic (`thumbnail.md`). The rules on pacing, sound, people, structure and safe areas also apply to comic videos.

Each rule came from a real decision on a real video. If the person asks for something different, their words win.

## Look
- **Minimal and close to the original.** "Cool subtitles and a few icons, not too much." Gaming screen recordings may be more creative.
- **Fonts:** DM Sans for captions and labels, DM Serif Text for key words and giant words, DM Mono for code. Files are bundled. DM Serif Text has one weight: get emphasis from size, colour or italic.
- **Colours:** khaki #b3a87f, black #0a0b0e, wall white #ecefe8, with dark khaki #6b6349 for small labels on white. They come from the person's two caps on a wall. The item being talked about turns black with khaki words; the rest are wall white. The earlier orange #e2510b is only for when they ask.
- **Khaki words only on black.** The room's wall is nearly khaki, so khaki text on it disappears. Giant words on the wall are black; the key one is italic.
- Things with a real colour (a LIVE badge, a flag) keep it.
- **Captions:** wall-white words on a small black strip, key words khaki serif. Words start dim and light up as they are spoken.
- **No color grading.** It was tried and dropped. Keep the footage's own colours unless asked.

## Where things go (1080x1920)
TikTok covers parts of the screen, and a posted video had its subtitles blocked. Keep all text and graphics out of:
- the top 200 px
- the bottom 370 px (below y 1550)
- the right 150 px between y 800 and 1550

Captions sit at y 206-313, graphics below them at y 346-740 (cards that replace the caption may start at 222), the pill caption at y 606, names at y 1440. A graphic must not touch the pill or cover the face. The limits are careful estimates, not official TikTok numbers. `check.py` tests them.

## Pacing
Trim pauses to about 0.2 s, cut "uh"s and repeated words, and speed the whole video up by 5%. Never more than 5%: they want it tighter but natural. If it still drags, cut words instead.

## Sound
Voice at -16 LUFS. Quiet effects on things that visibly happen. No music. About 5 effects a minute, only on key moments: more was called too many. No long, heavy bass; the biggest moment gets a short, slightly louder thud. Keep the voice rolling while graphics pop up, and keep bursts of graphics fast: they catch the eye, nobody reads them all.

## Structure that worked
1. Cold open: the best line in the video. No greeting.
2. What this is about, in one sentence.
3. One simple example carried through the video.
4. Something held back and paid off later.
5. End on a question, or on what to do next.

## People
- Put a name label on every speaker. If a name or its spelling is unclear, ask; never guess.
- Check that guests agreed to be posted, unless the person already said so.
- Blur commenters' names and photos. Leave out school names and anything private on screen.
- Only show an opinion or verdict the speaker actually gave.
- Be open about who made what: if a video judges Claude, Anthropic or a rival, say in chat that you are Claude, made by Anthropic.

## Soft eye fix
For eye whites that look orange or red on camera. It is a touch-up only. The person chose the soft strength; strong looked grey. `BX BY BW BH` set the band where the eyes are (default 60 600 960 400), and it must not reach the mouth. With black bars and a lower head, `BY=780` worked. It assumes a face about as large as in a close selfie shot. Look at the result at full size, including blinks. Skip it if the eyes look fine.

## Gaming look
For the person's gaming channel. Lime #cbff1a, white and near-black #12121c, in place of khaki, wall white and black.

- **Talking to the camera: keep it as simple as the main channel.** Real room, caption pill, big serif words, only the colours change. A themed version (night room, moon, cowboy hat) was made and rejected: "keep it simple like the others but with these colors".
- **Never blur, darken or change their room or screen without asking.** A blurred monitor was sent back: "why are you blurring parts of my video?" If something on screen looks private, point it out and let them decide.
- **Screen recordings of a game** can be more creative: lift the real items (cards, players) off the recording and animate them, one at a time, with soft sounds that match the items.
- **Thumbnail:** the same comic format as the main channel (`thumbnail.md`), on lime dots with a white bubble, and one small drawing about the game. A LIVE tag stays red. This replaced the earlier plain lime background with items fanned behind.

To switch the colours, run this once inside the build folder, right after `new.sh`. It changes only that build's copies:
```
perl -pi -e 's/#b3a87f/#cbff1a/g;s/0xb3a87f/0xcbff1a/g;s/#0a0b0e/#12121c/g;s/#ecefe8/#ffffff/g;s/#6b6349/#12121c/g' style.css thumb.py
```

## "Tech or Trash?" series
The story first, then "is this tech or trash?", the speaker's own verdict with a reason, then viewers vote in the comments. Label it with the episode number. Give a verdict only when the speaker gives one, and never show it on the thumbnail.
