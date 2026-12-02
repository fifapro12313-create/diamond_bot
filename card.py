from PIL import Image, ImageDraw, ImageFont

BG_PATH = "1796206392930.jpg"

def create_profile_card(user_name, server_name, level, rank, messages, xp, avatar_path=None):
    img = Image.open(BG_PATH).convert("RGBA")
    draw = ImageDraw.Draw(img)

    try:
        font_big = ImageFont.truetype("arial.ttf", 75)
        font_mid = ImageFont.truetype("arial.ttf", 45)
    except:
        font_big = ImageFont.load_default()
        font_mid = font_big

    # الاسماء اللي فوق في الصورة
    draw.text((350, 85), f"USER: {user_name}", fill="white", font=font_mid)
    draw.text((350, 140), f"SERVER: {server_name}", fill="white", font=font_mid)

    # الارقام اللي بتتغير تلقائي - مظبوطة على مكانها في الصورة الزرقا بتاعتك
    draw.text((720, 610), str(level), fill="black", font=font_big)      # LEVEL
    draw.text((720, 860), f"#{rank}", fill="black", font=font_big)      # RANK
    draw.text((720, 1110), str(messages), fill="black", font=font_big)  # MESSAGES
    draw.text((720, 1370), str(xp), fill="black", font=font_big)        # XP

    img.save("final_card.png")
    return "final_card.png"

# عشان لو اي كود تاني بينده عليها باسم مختلف
create_card = create_profile_card
