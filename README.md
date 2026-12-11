# Quad Hunter Discord Bot

A small Discord bot that generates random four-character username ideas and labels their patterns.

## Commands
- `/generate amount:10` — generate 1–20 ideas.
- `/help` — show usage.

This bot generates suggestions only. It does not check Discord username availability, automate account changes, or bypass Discord protections.

## Setup
1. Install Python 3.10 or newer.
2. Install dependencies: `pip install -r requirements.txt`
3. Set an environment variable named `DISCORD_TOKEN` to your bot token.
4. Run: `python bot.py`

Never put your bot token in GitHub or share it in chat.

## Discord setup
Invite your application to your server with the `bot` and `applications.commands` scopes. The bot needs permission to send messages. Slash commands may take a short time to appear after the first start.
