import discord
from discord.ext import commands
import os
from database import Database
from card import create_profile_card

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="!", intents=intents)
db = Database(os.getenv("MONGO_URL"))

@bot.event
async def on_ready():
    print(f"✅ DIAMOND Online as {bot.user} - JEWEL SUPPORT")
    await bot.change_presence(activity=discord.Game(name="💎 DIAMOND | !help"))

# --- اوامر الاقتصاد ---
@bot.command(aliases=["p"])
async def profile(ctx, member: discord.Member = None):
    member = member or ctx.author
    user = await db.get_user(member.id)
    # الكارت السماوي اللي عملناه
    file = await create_profile_card(member, user)
    await ctx.send(file=file)

@bot.command()
async def balance(ctx, member: discord.Member = None):
    member = member or ctx.author
    user = await db.get_user(member.id)
    await ctx.send(f"💎 رصيد {member.mention}: **{user['balance']:,}** DIAMOND")

@bot.command(aliases=["d"])
async def daily(ctx):
    user = await db.get_user(ctx.author.id)
    import random, time
    now = time.time()
    if now - user.get("last_daily", 0) < 86400:
        await ctx.send("⏳ انت استلمت المكافأة اليومية! تعال بكرة")
        return
    amount = random.randint(50000, 125000)
    await db.add_balance(ctx.author.id, amount)
    await db.set_daily(ctx.author.id, now)
    await ctx.send(f"🎁 مبروك {ctx.author.mention} استلمت **{amount:,}** DIAMOND من المكافأة اليومية!")

@bot.command()
async def rep(ctx, member: discord.Member):
    await db.add_rep(member.id)
    await ctx.send(f"⭐ {ctx.author.mention} اعطى +1 سمعة لـ {member.mention}")

@bot.command()
async def transfer(ctx, member: discord.Member, amount: int):
    if amount <= 0: return
    user = await db.get_user(ctx.author.id)
    if user['balance'] < amount:
        await ctx.send("❌ رصيدك لا يكفي")
        return
    await db.add_balance(ctx.author.id, -amount)
    await db.add_balance(member.id, amount)
    await ctx.send(f"✅ تم تحويل **{amount:,}** 💎 من {ctx.author.mention} الى {member.mention}")

# --- اوامر الادارة ---
@bot.command()
@commands.has_permissions(administrator=True)
async def ban(ctx, member: discord.Member, *, reason="No reason"):
    await member.ban(reason=reason)
    await ctx.send(f"🔨 تم حظر {member}")

@bot.command()
@commands.has_permissions(administrator=True)
async def kick(ctx, member: discord.Member, *, reason="No reason"):
    await member.kick(reason=reason)
    await ctx.send(f"👢 تم طرد {member}")

@bot.command()
@commands.has_permissions(manage_messages=True)
async def clear(ctx, amount: int = 10):
    await ctx.channel.purge(limit=amount+1)
    await ctx.send(f"🧹 تم مسح {amount} رسالة", delete_after=3)

@bot.command()
@commands.has_permissions(manage_channels=True)
async def lock(ctx):
    await ctx.channel.set_permissions(ctx.guild.default_role, send_messages=False)
    await ctx.send("🔒 تم قفل القناة")

@bot.command()
@commands.has_permissions(manage_channels=True)
async def unlock(ctx):
    await ctx.channel.set_permissions(ctx.guild.default_role, send_messages=True)
    await ctx.send("🔓 تم فتح القناة")

@bot.command()
@commands.has_permissions(moderate_members=True)
async def timeout(ctx, member: discord.Member, seconds: int = 60):
    import datetime
    await member.timeout(datetime.timedelta(seconds=seconds))
    await ctx.send(f"⏱️ تم تقييد {member} لمدة {seconds} ثانية")

bot.run(os.getenv("TOKEN"))