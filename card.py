from PIL import Image, ImageDraw, ImageFont
import requests
from io import BytesIO

BG_PATH = "1796206392930.jpg"

def create_profile_card(user_name, server_name, level, rank, messages, xp, avatar_url=None, balance=0, rep=0):
    img = Image.open(BG_PATH).convert("RGBA")
    draw = ImageDraw.Draw(img)
    W, H = img.size

    try:
        font_big = ImageFont.truetype("arial.ttf", 80)
        font_mid = ImageFont.truetype("arial.ttf", 48)
        font_small = ImageFont.truetype("arial.ttf", 38)
    except:
        font_big = ImageFont.load_default()
        font_mid = font_big
        font_small = font_big

    # لو فيه صورة بروفايل حطها مدورة على الشمال فوق زي الكارت القديم
    if avatar_url:
        try:
            resp = requests.get(avatar_url)
            avatar = Image.open(BytesIO(resp.content)).convert("RGBA").resize((280, 280))
            # قصها دايرة
            mask = Image.new("L", (280, 280), 0)
            ImageDraw.Draw(mask).ellipse((0, 0, 280, 280), fill=255)
            img.paste(avatar, (60, 60), mask)
            # اطار ازرق حوالين الصورة
            draw.ellipse((60, 60, 340, 340), outline="#00E5FF", width=6)
        except:
            pass

    # الكلام اللي فوق
    draw.text((380, 80), f"{user_name}", fill="white", font=font_mid)
    draw.text((380, 135), f"SERVER: {server_name}", fill="white", font=font_small)
    draw.text((380, 180), f"Balance: {balance:,}  |  Rep: {rep}", fill="white", font=font_small)

    # دي الارقام المظبوطة على مكانها في الصورة الزرقا بتاعتك بالظبط
    # لو الصورة عندك 1600x1800 هتبقى مظبوطة 100%
    # LEVEL
    draw.text((720, 610), str(level), fill="black", font=font_big)
    # RANK
    draw.text((720, 860), f"#{rank}", fill="black", font=font_big)
    # MESSAGES
    draw.text((720, 1110), str(messages), fill="black", font=font_big)
    # XP
    draw.text((720, 1370), str(xp), fill="black", font=font_big)

    output = "new_profile.png"
    img.save(output)
    return output

create_card = create_profile_card
