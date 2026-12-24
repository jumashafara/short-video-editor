# Thumbnail, title and caption

## Thumbnail
Approved look: peach #ffb58a, line 1 in huge DM Sans capitals, line 2 in DM Serif Text italic, both dark and nearly full width, the person cut out below. No bar, no label, no sticker.

```
python3 thumb.py frame 1 14.0 f.png       # clip 1 at 14.0 s
python3 thumb.py cut f.png cut.png        # then look at grid.png
python3 thumb.py make cut.png "LINE 1" "line 2" -22 62 1242 out.png
```
- Grab 6-8 candidate frames and compare them. Pick eyes on the camera and a face that matches the message.
- The automatic cutout often keeps the chair or loses a dark shoulder. Trace it by hand: read points off the grid (100 px squares) in `grid.png`, write `mask.json`, and run `cut` again. Zoom into the edges before accepting.
- The last three `make` numbers are left, top and width of the photo. The head should start just below line 2.
- Line 1: 2-3 words. Line 2 finishes the thought or leaves a question. Don't give the ending away.
- Keep words between y 240 and 1680, because the profile grid crops to 3:4. `thumb_check.png` shows the small size, and it must still read there.

## Title and caption
- Title: the main keyword early, plain words, under about 60 characters, and true to the video.
- Caption: one hook line, one line on what they get, a question to comment on, 3-5 specific hashtags.
- Offer a pinned comment that restarts the question.
- If a time or price is mentioned, add the place or currency.
