import os
import random
import string

import discord
from discord import app_commands

TOKEN = os.getenv("DISCORD_TOKEN")
CHARS = string.ascii_lowercase + string.digits

intents = discord.Intents.default()
client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)


def generate_quads(amount: int) -> list[str]:
    results = set()
    while len(results) < amount:
        results.add("".join(random.choices(CHARS, k=4)))
    return sorted(results)


def classify(name: str) -> str:
    a, b, c, d = name
    if a == b == c == d:
        return "AAAA"
    if a == b and c == d:
        return "AABB"
    if a == c and b == d:
        return "ABAB"
    if a == b or b == c or c == d:
        return "Pair"
    return "Random"


@client.event
async def on_ready():
    await tree.sync()
    print(f"Signed in as {client.user}")


@tree.command(name="generate", description="Generate random four-character username ideas")
@app_commands.describe(amount="How many ideas to generate (1–20)")
async def generate(interaction: discord.Interaction, amount: app_commands.Range[int, 1, 20] = 10):
    names = generate_quads(amount)
    lines = [f"`{name}` — {classify(name)}" for name in names]
    await interaction.response.send_message(
        "**Four-character username ideas**\n" + "\n".join(lines),
        ephemeral=True,
    )


@tree.command(name="help", description="Show the bot's commands")
async def help_command(interaction: discord.Interaction):
    await interaction.response.send_message(
        "`/generate` — generate 1–20 random four-character username ideas.\n"
        "This bot generates ideas only; it does not check availability or claim names.",
        ephemeral=True,
    )


if not TOKEN:
    raise RuntimeError("Set the DISCORD_TOKEN environment variable before starting the bot.")

client.run(TOKEN)
