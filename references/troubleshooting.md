# When something goes wrong

- **Video looks stretched:** the pixel shape is not 1:1. Stills hide this. Put `setsar=1` after any uneven scale. `check.py` tests it.
- **Picture turns grey:** a gray mask taken from a `split` can turn the whole picture gray in ffmpeg. `check.py` compares the colour with the original, but look at a frame too.
- **"Fix CAP so there is one caption word per spoken word":** it lists where they differ. Tokens must match the transcript one for one. Use `§` where the caption shows two words for one spoken token, and `_` to hide a spoken word.
- **Transcript is missing a passage:** the transcriber sometimes skips one. Cut that part out and transcribe it alone before assuming the video is wrong.
- **Captions late or early after a change:** run `transcribe.sh seg/base.mov tb` again after every new `base.py`.
- **spans.py finds one long span, or cuts words:** the room is noisy or the voice quiet. Pass another level, for example `python3 spans.py -28`, after removing plan.json.
- **An animated line jumps:** give SVG paths `pathLength="1000"`, not 1, because offsets are rounded.
- **An element shows too early:** a later `fromTo` on something already animated needs `immediateRender:false`.
- **A graphic layer fails to render:** read `r_ovb.log`. Rendering beside another heavy job can fail; run it again alone.
- **Words cover each other:** big words sit at y 300-590, the pill at 606. Move the graphic, not the pill.
- **Scripts misbehave in zsh:** run them with `bash`.
- **ffmpeg has no drawtext:** draw text with the kit or with HTML and `chrome.sh`.
- **ffmpeg 9:** `-filter_complex_script` is gone; use `-/filter_complex file`.
