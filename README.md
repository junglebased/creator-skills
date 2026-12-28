# Creator Skills for Claude

Claude skills that turn the posts you save into a content system: six that work alone, and a Content Factory that chains them from idea to a ready-to-post piece.

| Skill | What it does |
|---|---|
| **`/dl`** | Downloads any link (Instagram reels, carousels, stories, **your saved collections**, TikTok, YouTube, X, Vimeo, Pinterest) into a folder, with the caption next to it. Free, no daily caps, full quality. |
| **`/formula`** | Give it an account, a saved collection or a list of posts. It downloads everything, **looks at every post** (cover, slides, video frames, transcript, caption, metrics) and writes a **Format DNA** report: hook bank, viral elements with lift scores, design system, caption formula, CTA bank, format templates. Then give it an idea and it makes it **in that format with your brand kit**, designed in Claude Design. |
| **`/brand-identity`** | Builds one coherent brand for a person, studio or client: discovery from existing files, positioning + archetype, voice and messaging, visual identity (palette, type, logo brief), then an A4 brand book (HTML + PDF) and a `brand-kit.md` that `/formula` reads. |
| **`/transcribe`** | Free local transcription on Apple Silicon (Whisper large-v3-turbo via MLX). Text, timecoded, SRT/VTT, paper-edit Markdown. |
| **`/dm`** | Plans a "comment a word, get it in your DMs" flow for a post: keyword, private reply, landing link, consent line, welcome mail, and a pre-publish check so the caption never promises a DM it cannot send. |
| **`/visual-index`** | Index every photo and video frame of a shoot (scene-detected frame grabs, contact sheets), tag each still (shot, topic, light, cinematic quality 1–5, crop fit, text-safe area), then pick visuals per slide with no-repeat + diversity rules and a used-in ledger. |

Built by a documentary filmmaker ([@junglebased](https://instagram.com/junglebased)) who got tired of a Telegram bot saying "5 downloads a day".


## Content Factory skills (one piece = one folder, see `docs/CF-PIECE-CONTRACT.md`)
`/cf-brief` → `/cf-source-gate` → `/visual-index` (index + select + series look) → `/cf-copy` → `/cf-design` → `/cf-caption-cta` → `/cf-qa` → `/cf-publish-pack`.
Shared rules (line breaks, one Claude Design canvas with Swipe view, one grade per piece): `docs/CF-PRODUCTION-RULES.md`. `cf-qa` and `cf-publish-pack` ship scripts; the others are method skills that build on `/formula`, `/transcribe` and your brand kit.

## How the skills connect

Arrows follow the files: what one skill hands to the next. The [Creator Skills page](https://berkaytunali.com/tools/creatorskills/) has an interactive version where you can tap a skill.

<!-- skill-map:start -->
```mermaid
flowchart TB
  ndl(["/dl"])
  ntranscribe(["/transcribe"])
  nformula(["/formula"])
  nbrand_identity(["/brand-identity"])
  nvisual_index(["/visual-index"])
  ncf_brief["/cf-brief"]
  ncf_source_gate["/cf-source-gate"]
  ncf_copy["/cf-copy"]
  ncf_design["/cf-design"]
  ncf_caption_cta["/cf-caption-cta"]
  ncf_qa["/cf-qa"]
  ncf_publish_pack["/cf-publish-pack"]
  ndm(["/dm"])
  nyt_plan["/yt-plan"]
  nyt_viral["/yt-viral"]
  nyt_script["/yt-script"]
  nyt_package["/yt-package"]
  nyt_edit["/yt-edit"]
  nyt_chapters["/yt-chapters"]
  nyt_shorts["/yt-shorts"]
  nyt_seo["/yt-seo"]
  nyt_comment["/yt-comment"]
  nyt_retention["/yt-retention"]
  nyt_audit["/yt-audit"]
  ncf_brief ==> ncf_source_gate
  ncf_source_gate ==> nvisual_index
  nvisual_index ==> ncf_copy
  ncf_copy ==> ncf_design
  ncf_design ==> ncf_caption_cta
  ncf_caption_cta ==> ncf_qa
  ncf_qa ==> ncf_publish_pack
  ndl --> nformula
  ntranscribe --> nformula
  nvisual_index --> nformula
  ntranscribe --> ncf_source_gate
  nformula --> ncf_brief
  nformula --> ncf_copy
  nformula --> ncf_design
  nvisual_index --> ncf_design
  nbrand_identity -.-> nformula
  nbrand_identity -.-> ncf_brief
  ncf_publish_pack -.-> nformula
```

Round = works alone · square = Content Factory step · thick = the factory order · thin = one skill uses another · dotted = `brand-kit.md` (later steps read it too, see the table) and results coming back to `/formula`.

<details><summary>Every connection as a table</summary>

| From | Hands over | To |
|---|---|---|
| `/cf-brief` | brief.md | `/cf-source-gate` |
| `/cf-source-gate` | cleared sources | `/visual-index` |
| `/visual-index` | selected visuals | `/cf-copy` |
| `/cf-copy` | slides.json | `/cf-design` |
| `/cf-design` | finished slides | `/cf-caption-cta` |
| `/cf-caption-cta` | caption.md | `/cf-qa` |
| `/cf-qa` | QA.md | `/cf-publish-pack` |
| `/dl` | posts and captions | `/formula` |
| `/transcribe` | transcripts | `/formula` |
| `/visual-index` | a visual per slide | `/formula` |
| `/transcribe` | timecoded quotes | `/cf-source-gate` |
| `/formula` | reference format, hook bank | `/cf-brief` |
| `/formula` | hook bank, format template | `/cf-copy` |
| `/formula` | the design step | `/cf-design` |
| `/visual-index` | graded pictures | `/cf-design` |
| `/brand-identity` | brand-kit.md | `/formula` |
| `/brand-identity` | brand-kit.md | `/cf-brief` |
| `/brand-identity` | brand-kit.md | `/cf-copy` |
| `/brand-identity` | brand-kit.md | `/cf-design` |
| `/brand-identity` | brand-kit.md | `/cf-caption-cta` |
| `/brand-identity` | brand-kit.md | `/cf-qa` |
| `/cf-publish-pack` | 48-hour results | `/formula` |

</details>
<!-- skill-map:end -->

The map lives in `docs/skill-map.json`. After adding a skill or a link, run `python3 scripts/skill_map.py`: it checks the map against the skills and rewrites this section.

## What a Format DNA report looks like

From a real run on 26 saved posts:

```
Rules (lift = share in top posts / share in bottom posts)
open-loop (answer at the end)       top 75%   low 0%    lift 16.0
community identity                  top 75%   low 12%   lift 4.7
debate trigger                      top 38%   low 0%    lift 8.6
human-scale number                  top 38%   low 0%    lift 8.6
60+ words per slide                 -> only in the flops
```
…plus every hook verbatim and as a fill-in template, palette clusters in hex, type and layout rules, a one-paragraph brief for Claude Design, and F1–F7 format skeletons mapped to idea types.

## Install

Requirements: macOS or Linux, Python 3.10+, `ffmpeg`. `/transcribe` needs Apple Silicon and [`uv`](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/junglebased/creator-skills.git
cd creator-skills
./install.sh            # copies skills to ~/.claude/skills and installs yt-dlp + gallery-dl in a local venv
```

Then in Claude Code:

```
/formula https://www.instagram.com/<account>/
/formula https://www.instagram.com/<you>/saved/<collection>/<id>/
/formula make "my idea" --brand mybrand
/dl ~/refs https://www.instagram.com/reel/XXXX/
```

**Claude.ai / Desktop:** upload the zips from `dist/` under *Settings → Capabilities → Skills*. (`/formula` and `/dl` need a shell with network access, so they work best in Claude Code.)

### Your brand kit
Copy `skills/formula/brands/_template.md` to `~/.claude/skills/formula/brands/<yourbrand>.md` and fill it in: voice, banned words, colors (hex), fonts, CTA per content pillar, your "10x layer". `make` mode reads it. Brand kits stay local and are git-ignored.

### Logins
Instagram photos, carousels and saved collections need you to be logged in to Instagram in your browser (`chrome` by default; set `FORMULA_BROWSER=firefox` etc.). The tools read the browser's cookies locally. Nothing is sent anywhere else, and no passwords are ever asked for.

## How `/formula` works

```
link ──► fetch (gallery-dl / yt-dlp) ──► build: contact sheets, video frames, palette, transcripts, metrics
     ──► select top 30% + bottom 5 ──► parallel agents look at each post (codebook.md schema)
     ──► synth: lift table + hook bank (counted by script, not by vibe)
     ──► FORMAT_DNA.md ──► make: idea → template → brand kit → Claude Design
```

Every analysis is saved, so models pile up into a library (`/formula library`) and your own post results can be fed back (`_performance.csv`).

## Honest limits
- Instagram doesn't expose view counts to these tools; ranking falls back to likes (and comments for video). Use `build --baseline` to normalise by each account's median.
- Small samples give direction, not proof. The report says so.
- Whisper hallucinates on music-only videos; `/formula` filters that out.

## YouTube skills (`/yt-*`)
Eleven skills for the YouTube workflow, vendored unmodified from [Jakeschincariol/youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill) (MIT, license in `skills/LICENSE-youtube-agent-skill.txt`; pinned at commit `a2feb21`):

`/yt-plan` `/yt-script` `/yt-package` `/yt-edit` `/yt-retention` `/yt-chapters` `/yt-seo` `/yt-shorts` `/yt-viral` `/yt-comment` `/yt-audit`

- They **do not publish or upload anything**. They only produce text (scripts, titles, chapters, plans) and run small stdlib-only Python helpers on local files. No network calls, no API keys.
- They read your voice from `~/.claude/youtube/voice.md`. `install.sh` copies the template (`skills/yt-voice-template/voice.md`) there once and never overwrites it. Fill it in before first use.
- `yt-chapters` and `yt-viral` load files from `yt-edit` and `yt-script`, so install all eleven together (the script does).

## Use responsibly
Download for reference and analysis. Don't repost other people's work. Respect each platform's terms and creators' rights; `/formula` abstracts hooks into templates instead of copying them.

## License
MIT
