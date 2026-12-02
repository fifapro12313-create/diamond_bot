import discord
from discord.ext import commands
import os
from database import get_user, add_xp
from card import create_profile_card

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

@bot.command(name="test123")
async def test123(ctx):
    await ctx.send("الكود الجديد وصل يا معلم - الزرقا جاية")

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

@bot.event
async def on_message(message):
    if message.author.bot:
        return
    add_xp(message.author.id, message.guild.id, 10)
    await bot.process_commands(message)

@bot.command(name="profiile")
@bot.command(name="profile")
async def profile(ctx):
    data = get_user(ctx.author.id, ctx.guild.id)
    xp = data.get("xp", 0)
    messages = data.get("messages", 0)
    balance = data.get("balance", 56440)
    rep = data.get("rep", 0)
    level = int((xp / 100) ** 0.5) + 1
    rank = data.get("rank", 1)

    avatar = ctx.author.display_avatar.url if ctx.author.display_avatar else None

    path = create_profile_card(
        user_name=ctx.author.display_name,
        server_name=ctx.guild.name,
        level=level,
        rank=rank,
        messages=messages,
        xp=xp,
        avatar_url=avatar,
        balance=balance,
        rep=rep
    )
    await ctx.send(file=discord.File(path))

bot.run(os.getenv("DISCORD_TOKEN"))
