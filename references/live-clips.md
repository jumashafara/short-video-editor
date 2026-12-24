# Clips from a TikTok live or podcast

## Finding them
Transcribe the whole recording, then list candidates with start, end, speaker, the hook line and an honest viral rating with a reason. Prefer sections where one person makes one point from start to finish. A clip stitched from scattered parts was dropped as "not well guided"; if stitching is the only way, say so before the storyboard.

## Sync first
Live recordings lose bits of sound, so word times from a full-length transcript drift from the picture (5.8 s at minute 37 once).
1. Cut the section out on its own: `ffmpeg -ss START -t LEN -i live.mp4 -c:v libx264 -crf 14 -c:a pcm_s16le -af aresample=async=1:first_pts=0 section.mov`
2. Transcribe that section, and use only its times.
3. Check the lips on p, b and m sounds in several places. The delay changes during one live (0.49 s, then 0.55 s, then 0). Fix it before cutting.

## Picture
- The live screen is covered in buttons and guest boxes. Crop the clean face area and place it as a rounded card on cream #f0ece2, with graphics above or below, never over the mouth.
- Voice-only guest: no webcam. Use a dark name bar with a sound wave driven by their voice, and let one graphic grow through the clip, such as a job post filling in.
- Name every speaker. Set each speaker to the same loudness separately, because guests are usually quieter.

This layout is not in the kit yet: `base.py` handles clips where the person fills the frame. Build the card with ffmpeg, then use `kit.py` for captions and graphics as usual.

## Endings
The transcriber often drops very short last lines. Time those from the sound level. Watch for repeated words hiding in the joins ("life life").
