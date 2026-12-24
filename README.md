# short-video-editor

A Claude Code skill that edits vertical short videos in my style: storyboard, cuts, captions, graphics, sound effects, checks and a thumbnail.

## Put it on another computer

1. Install [Claude Code](https://claude.com/claude-code) and [GitHub CLI](https://cli.github.com), then sign in with `gh auth login`.
2. Get the skill:
   ```bash
   gh repo clone jumashafara/short-video-editor ~/.claude/skills/short-video-editor
   ```
3. See what else is needed:
   ```bash
   bash ~/.claude/skills/short-video-editor/setup.sh
   ```
4. Open Claude Code in your video folder and say: *"Storyboard the video in raw/my-clip.mp4"*.

The first run downloads the speech model, so it is slower.

## Get the latest version

```bash
git -C ~/.claude/skills/short-video-editor pull
```

Made and tested on a Mac with Apple silicon. Not tested on Linux; on Windows it needs WSL.

## Not included

Raw videos, finished videos, photos and transcripts stay out of this repo.

## Other people's work in here

DM Sans, DM Serif Text and DM Mono are under the SIL Open Font License. GSAP is under its [standard license](https://gsap.com/standard-license).
