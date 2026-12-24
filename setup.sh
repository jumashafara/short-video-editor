#!/bin/bash
# Checks this computer. Installs nothing: it prints the command for anything missing.
M=0; miss(){ echo "MISSING  $1"; echo "         $2"; M=1; }
case "$(uname)" in Darwin) I="brew install";; *) I="sudo apt install";; esac
command -v ffmpeg >/dev/null && command -v ffprobe >/dev/null && echo "ok  ffmpeg" || miss ffmpeg "$I ffmpeg"
command -v python3 >/dev/null && echo "ok  python3" || miss python3 "$I python3"
command -v node >/dev/null && echo "ok  node" || miss node "$([ "$(uname)" = Darwin ] && echo 'brew install node' || echo 'install Node 22 or newer from nodejs.org')"
command -v hyperframes >/dev/null && echo "ok  hyperframes $(hyperframes --version 2>/dev/null)" || miss hyperframes "npm install -g hyperframes@0.10.46"
[ -f "$HOME/.claude/skills/media-use/audio/assets/sfx/pop.mp3" ] && echo "ok  sound effects" || miss "sound effects (simple made-up ones are used until then)" "npx hyperframes skills update"
[ -n "$(find "$HOME/.cache/hyperframes/chrome" -type f -name 'chrome-headless-shell*' 2>/dev/null | head -1)" ] && echo "ok  headless Chrome" || miss "headless Chrome" "hyperframes doctor   (it says how to get it)"
[ $M = 0 ] && echo "Ready." || echo "Run the commands above, then run this again."
