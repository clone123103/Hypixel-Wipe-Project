import discord
from discord.ext import commands
import os
import requests
from dotenv import load_dotenv
from discord.ext import tasks
load_dotenv()

API_KEY = os.getenv("HYPIXEL_KEY")
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="!", intents=intents)

def get_player_count():
    url = f"https://api.hypixel.net/v2/counts?key={API_KEY}"
    response = requests.get(url)
    data = response.json()
    return data.get("playerCount", None)
@tasks.loop(seconds=1)
async def checkWipes():
    print("hi")

def is_wipe(old, new):
    return (
        old["prestige"] > 0 and new["prestige"] == 0 and
        old["xp"] > 0 and new["xp"] == 0 and
        old["cash"] > 0 and new["cash"] == 0
    )    

@bot.command()
async def players(ctx):
    count = get_player_count()
    if count is None:
        await ctx.send("Couldn't fetch player count 😢")
    else:
        await ctx.send(f"🌐 Hypixel currently has **{count}** players online!")
@bot.event
async def on_ready():
    checkWipes.start()
bot.run(TOKEN)
