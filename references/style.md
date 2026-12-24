# The approved style

Each rule came from a real decision on a real video. If the person asks for something different, their words win.

## Look
- **Minimal and close to the original.** "Cool subtitles and a few icons, not too much." Gaming may be more creative.
- **Fonts:** DM Sans for captions and labels, DM Serif Text for key words and giant words, DM Mono for code. Files are bundled. DM Serif Text has one weight: get emphasis from size, colour or italic.
- **Colours:** ink #17171c, orange #e2510b (key words, the point being made), green #12a150 (done, proven), white cards on the natural wall.
- **Captions:** words start dim and light up as they are spoken.
- **No color grading.** It was tried and dropped. Keep the footage's own colours unless asked.

## Where things go (1080x1920)
TikTok covers parts of the screen, and a posted video had its subtitles blocked. Keep all text and graphics out of:
- the top 200 px
- the bottom 370 px (below y 1550)
- the right 150 px between y 800 and 1550

Captions sit at y 218, graphics at y 222-740, the pill caption at y 606, names at y 1440. A graphic must not touch the pill or cover the face. The limits are careful estimates, not official TikTok numbers. `check.py` tests them.

## Pacing
Trim pauses to about 0.2 s, cut "uh"s and repeated words, and speed the whole video up by 5%. Never more than 5%: they want it tighter but natural. If it still drags, cut words instead.

## Sound
Voice at -16 LUFS. Quiet effects on things that visibly happen. No music. One bigger sound for the biggest moment.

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
Lime #cbff1a, white and near-black #12121c. Lift the real items (cards, players) off the screen recording and animate them, one at a time. Soft sounds that match the items. Thumbnail: lime background, two-word headline, cutout looking at the camera, items fanned behind.

## "Tech or Trash?" series
The story first, then "is this tech or trash?", the speaker's own verdict with a reason, then viewers vote in the comments. Label it with the episode number. Give a verdict only when the speaker gives one, and never show it on the thumbnail.
