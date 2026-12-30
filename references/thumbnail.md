# Thumbnail, title and caption

## Thumbnail
Every video gets a comic thumbnail, also when the video itself is classic: khaki dots, the title in a big speech bubble (line 1 in DM Sans capitals, line 2 in DM Serif Text italic), the person cut out below, and one small drawing that tells the point. No star, bar or label. Gaming videos use the same format in lime (`style.md`, gaming look). The earlier peach look is `thumb.py peach`, only when asked.

```
python3 thumb.py frame 1 14.0 f.png       # clip 1 at 14.0 s
python3 thumb.py cut f.png cut.png        # then look at grid.png
python3 thumb.py make cut.png "LINE 1" "line 2" 0 150 1080 out.png drawing.html
```
- Grab 6-8 candidate frames and compare them. Pick eyes on the camera and a face that matches the message.
- The automatic cutout often keeps the chair or loses a dark shoulder. Trace it by hand: read points off the grid (100 px squares) in `grid.png`, write `mask.json`, and run `cut` again. A rough cutout is the first thing people notice, so zoom to 4x on the hair, ears and shoulders before accepting: follow the real hair, leave no bits of the room, invent no shoulder.
- Always do the soft eye fix on the whites (`style.md`), and tone down blue or purple screen light on the face and hair. Change nothing else about the person.
- The last three `make` numbers are left, top and width of the photo. The head should start just below the bubble, and the drawing must not cover the face. `examples/comic-thumbnail/mk.py` has a drawing to copy.
- Line 1: 2-3 words. Line 2 finishes the thought or leaves a question. Don't give the ending away.
- Keep words between y 240 and 1680, because the profile grid crops to 3:4. `thumb_check.png` shows the small size, and it must still read there.

## Title and caption
- Title: the main keyword early, plain words, under about 60 characters, and true to the video.
- Caption: one hook line, one line on what they get, a question to comment on, 3-5 specific hashtags.
- Offer a pinned comment that restarts the question.
- If a time or price is mentioned, add the place or currency.
