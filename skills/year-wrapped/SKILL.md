---
name: year-wrapped
description: Creates an animated, story-style recap with music of the user's year with their AI agent. Use when they ask for their Wrapped, year in review, or recap of their year, chats or projects.
license: MIT
---

# Year Wrapped

Make a fun, honest, shareable recap of the user's year (default: the current year). Paths below are relative to the folder that holds this file.

## 1. Gather
Use whichever of these you have:
- A past-chat search tool: cover the whole year, month by month.
- Saved memory or notes files.
- For coding agents: git history and docs of the projects the user points you to.

Ask before reading anything outside the current project, including session logs. If you find too little, ask the user for 3 to 5 highlights and say the recap is partial.

## 2. Be truthful
Use only what you actually found. Never invent counts, hours, streaks or percentages. A sample cannot give totals, so write "a recurring theme" rather than a number you did not count.

## 3. Keep it shareable
Leave out health, money, religion, politics, relationship troubles, other people's names, secrets and confidential client or company details, unless the user asks to include one.

## 4. Build
Write a `data.json` shaped like `assets/example.json`: a `title` and a list of `cards`. Each card has `kicker`, `headline`, and either `body` or `list`.

Card order: title, top themes, biggest project, things built or shipped, a skill they picked up, a memorable moment, their archetype (a playful title tied to what they did, not a personality judgment), looking ahead.

Skip any card with no real material. Keep headlines to a few words, bodies under 25 words and lists to 4 items, so each card fits a phone screen.

Run `python3 scripts/build.py data.json wrapped.html` (use `python` if `python3` is missing). The template handles animation, controls and an original synthesised soundtrack. Do not add copyrighted songs.

Give the user the HTML file, or publish it privately if your tools can. Then ask what to change.
