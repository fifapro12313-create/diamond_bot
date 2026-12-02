from PIL import Image, ImageDraw, ImageFont
import discord, io

async def create_profile_card(member: discord.Member, user_data):
    # مقاس الكارت 1000x300
    img = Image.new("RGB", (1000, 300), (10, 10, 10))
    draw = ImageDraw.Draw(img)
    # اطار سماوي
    draw.rounded_rectangle([5,5,995,295], radius=25, outline=(0,212,255), width=3)
    # خلفية سماوية خفيفة
    draw.rounded_rectangle([20,20,980,280], radius=20, fill=(14,42,53))
    # دائرة الافاتار
    try:
        avatar_bytes = await member.display_avatar.read()
        avatar = Image.open(io.BytesIO(avatar_bytes)).resize((180,180)).convert("RGB")
        mask = Image.new("L", (180,180), 0)
        ImageDraw.Draw(mask).ellipse((0,0,180,180), fill=255)
        img.paste(avatar, (40,60), mask)
        draw.ellipse([40,60,220,240], outline=(0,212,255), width=4)
    except: pass

    try:
        font_big = ImageFont.truetype("arial.ttf", 50)
        font_small = ImageFont.truetype("arial.ttf", 32)
    except:
        font_big = ImageFont.load_default()
        font_small = font_big

    draw.text((250, 50), f"{member.name}", fill=(255,255,255), font=font_big)
    draw.text((250, 120), f"💎 Balance: {user_data['balance']:,}", fill=(0,212,255), font=font_small)
    draw.text((250, 170), f"⭐ Rep: {user_data.get('rep',0)}", fill=(255,255,255), font=font_small)
    draw.text((250, 210), f"JEWEL SUPPORT • DIAMOND", fill=(150,150,150), font=font_small)

    buffer = io.BytesIO()
    img.save(buffer, format="PNG")
    buffer.seek(0)
    return discord.File(buffer, filename="profile.png")