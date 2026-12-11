
import discord
from discord.ext import commands
import os

intents = discord.Intents.default()

bot = commands.Bot(
    command_prefix="!",
    intents=intents
)

@bot.event
async def on_ready():
    print(f"Bot online: {bot.user}")

@bot.command()
async def ping(ctx):
    await ctx.send("Pong! Bot is online.")

bot.run(os.environ["DISCORD_TOKEN"])
