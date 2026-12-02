import discord
from discord.ext import commands
import os
from database import get_user, add_xp
from card import create_profile_card

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user} - JEWEL DIAMOND ON")

@bot.event
async def on_message(message):
    if message.author.bot:
        return
    # كل رسالة بتزود XP
    add_xp(message.author.id, message.guild.id, 10)
    await bot.process_commands(message)

@bot.command(name="profile")
@bot.command(name="profie")
async def profile(ctx):
    user_data = get_user(ctx.author.id, ctx.guild.id)
    
    xp = user_data.get("xp", 0)
    messages = user_data.get("messages", 0)
    level = int((xp / 100) ** 0.5) + 1
    rank = user_data.get("rank", 1)

    # بيعمل الكارت الازرق بتاعك
    path = create_profile_card(
        user_name=ctx.author.display_name,
        server_name=ctx.guild.name,
        level=level,
        rank=rank,
        messages=messages,
        xp=xp
    )

    await ctx.send(file=discord.File(path))

TOKEN = os.getenv("DISCORD_TOKEN")
bot.run(TOKEN)
