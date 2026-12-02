from PIL import Image, ImageDraw, ImageFont
import os

BG_PATH = "1796206392930.jpg"

def create_profile_card(user_name, server_name, level, rank, messages, xp, avatar_path=None):
    print(f"LOADING BG: {BG_PATH} EXISTS: {os.path.exists(BG_PATH)}")
    img = Image.open(BG_PATH).convert("RGBA")
    print(f"BG SIZE: {img.size}")
    draw = ImageDraw.Draw(img)

    try:
        font_big = ImageFont.truetype("arial.ttf", 75)
        font_mid = ImageFont.truetype("arial.ttf", 45)
    except:
        font_big = ImageFont.load_default()
        font_mid = font_big

    draw.text((350, 85), f"USER: {user_name}", fill="white", font=font_mid)
    draw.text((350, 140), f"SERVER: {server_name}", fill="white", font=font_mid)

    draw.text((720, 610), str(level), fill="black", font=font_big)
    draw.text((720, 860), f"#{rank}", fill="black", font=font_big)
    draw.text((720, 1110), str(messages), fill="black", font=font_big)
    draw.text((720, 1370), str(xp), fill="black", font=font_big)

    # اسم جديد عشان مايجبش الصورة القديمة المتخزنة
    output = f"profile_{user_name}.png"
    img.save(output)
    print(f"SAVED: {output}")
    return output

create_card = create_profile_card
