# year-wrapped

**A free, open-source agent skill that turns your year of building into an animated story, with its own soundtrack.**

For Claude Code, Codex, OpenCode and other agents that read `SKILL.md` skills.

![Sample cards from year-wrapped](docs/preview.png)

## Install

With the [skills CLI](https://skills.sh) (needs Node.js):

    npx skills add ezmeerdev/year-wrapped

Or copy it by hand:

    git clone https://github.com/ezmeerdev/year-wrapped
    mkdir -p ~/.agents/skills
    cp -r year-wrapped/skills/year-wrapped ~/.agents/skills/

| Agent | Personal skills folder |
|---|---|
| Codex, OpenCode | `~/.agents/skills/` |
| Claude Code | `~/.claude/skills/` |

In the Claude app, zip the `skills/year-wrapped` folder and upload it as a skill.

## Use

Ask your agent: **"Make my 2026 Wrapped"**

## What you get

- Story cards with progress bars, moving backgrounds and animated type
- An original synth track generated in the browser
- One self-contained HTML file (needs Python 3 to build)

## Try the sample

    python3 skills/year-wrapped/scripts/build.py skills/year-wrapped/assets/example.json wrapped.html

## Privacy

The skill asks agents to use only what they can actually find, and to leave out sensitive topics and other people's names. Always check your recap before sharing it.

Not affiliated with Spotify, Anthropic, OpenAI or OpenCode. MIT licensed.
