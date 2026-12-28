#!/usr/bin/env bash
# Install creator-skills into ~/.claude/skills (keeps your existing brand kits).
# Safe re-run: never replaces a file that is newer on your side (rsync --update);
# anything it does replace is first saved to $DST/.install-backup/<timestamp>/.
set -euo pipefail
SRC="$(cd "$(dirname "$0")" && pwd)/skills"
DST="${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}"
BAK="$DST/.install-backup/$(date +%Y%m%d-%H%M%S)"
mkdir -p "$DST"

# YouTube skills (MIT, github.com/Jakeschincariol/youtube-agent-skill): voice file they read; never overwrite yours
YT_SKILLS="yt-script yt-package yt-edit yt-comment yt-plan yt-viral yt-retention yt-shorts yt-seo yt-chapters yt-audit"
YT_DIR="${CLAUDE_YOUTUBE_DIR:-$HOME/.claude/youtube}"
mkdir -p "$YT_DIR"
[ -e "$YT_DIR/voice.md" ] || cp "$SRC/yt-voice-template/voice.md" "$YT_DIR/voice.md"

for s in dl formula transcribe visual-index cf-brief cf-source-gate cf-copy cf-design cf-caption-cta cf-qa cf-publish-pack brand-identity dm $YT_SKILLS; do
  mkdir -p "$DST/$s"
  # --update: skip files that are newer locally. --backup-dir: keep whatever does get replaced.
  # brand kits you already have are never touched.
  rsync -a --update --backup --backup-dir="$BAK/$s" --exclude 'brands/*.md' "$SRC/$s/" "$DST/$s/"
done
mkdir -p "$DST/formula/brands"
cp -n "$SRC/formula/brands/"*.md "$DST/formula/brands/" 2>/dev/null || true

# yt-dlp + gallery-dl in a venv shared by the skills
if ! command -v gallery-dl >/dev/null || ! command -v yt-dlp >/dev/null; then
  python3 -m venv "$DST/.venv"
  "$DST/.venv/bin/pip" install -q --upgrade yt-dlp gallery-dl
fi

command -v ffmpeg >/dev/null || echo "!! ffmpeg not found: brew install ffmpeg (needed for frames, sheets, merging)"
command -v uv >/dev/null || echo "!! uv not found (only needed for /transcribe): brew install uv"
echo "Installed: /dl /formula /transcribe /visual-index /brand-identity /dm + Content Factory cf-* -> $DST"
echo "Installed: $(echo "$YT_SKILLS" | sed 's/yt-/\/yt-/g') (fill $YT_DIR/voice.md first)"
[ -d "$BAK" ] && echo "Replaced files were backed up to: $BAK"
echo "Next: create your brand kit -> cp $DST/formula/brands/_template.md $DST/formula/brands/<brand>.md"
