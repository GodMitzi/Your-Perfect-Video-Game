# 🎮 Game Quiz Discord Bot

A Discord bot that recommends **free-to-play** video games based on a 15-question quiz. Uses the [FreeToGame API](https://www.freetogame.com/api-doc) – **no signup or API key required!**

## Quick Start

1. **Read the full setup guide:** `SETUP_GUIDE.md` – step-by-step instructions for everything.
2. Copy `.env.example` to `.env` and add your Discord bot token (that's all you need!).
3. Run: `pip install -r requirements.txt` then `python bot.py`

## Features

- `/gamequiz` – 15-question multiple-choice quiz
- Questions cover: genres, play style, time, solo/multiplayer, story vs action, competitive vs casual, setting, platform (PC/browser), pace, skill level, and more
- Matching algorithm maps answers to FreeToGame filters
- Results show: game name, cover image, description, why it matched, genre, release date, and a link to play for **free**

## No API Key Required

The bot uses **FreeToGame.com** – a free public API with 400+ free-to-play games. No registration, no credit card, no API key. You only need your Discord bot token.

## Files

| File | Purpose |
|------|---------|
| `bot.py` | Main Discord bot with slash command and quiz logic |
| `quiz_data.py` | 15 quiz questions and answer mappings |
| `matcher.py` | Maps quiz answers to FreeToGame API parameters |
| `freetogame_client.py` | Fetches games from FreeToGame (no auth) |
| `requirements.txt` | Python dependencies |
| `SETUP_GUIDE.md` | Complete setup and deployment instructions |
| `Procfile` / `railway.json` / `render.yaml` | Deployment configs for 24/7 hosting |

## Hosting

Deploy to **Railway** or **Render** for free 24/7 hosting. Full instructions are in `SETUP_GUIDE.md`. You only need to set `DISCORD_BOT_TOKEN` – no game API key!
