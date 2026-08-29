# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, random, os

W, H = 600, 800
img = Image.new('RGB', (W, H))
draw = ImageDraw.Draw(img)

# ===== 背景渐变 =====
for y in range(H):
    t = y / H
    if t < 0.4:
        r = int(45 + (90-45)*(t/0.4))
        g = int(35 + (70-35)*(t/0.4))
        b = int(55 + (50-55)*(t/0.4))
    elif t < 0.65:
        r2 = (t-0.4)/0.25
        r = int(90 + (130-90)*r2)
        g = int(70 + (95-70)*r2)
        b = int(50 + (45-50)*r2)
    else:
        r2 = (t-0.65)/0.35
        r = int(130 + (60-130)*r2)
        g = int(95 + (40-95)*r2)
        b = int(45 + (25-45)*r2)
    draw.line([(0,y),(W,y)], fill=(r,g,b))

# ===== 远山剪影 =====
for i in range(5):
    base_y = int(H*0.52 + i*8)
    pts = [(0, H)]
    for x in range(0, W+10, 15):
        h = 30 + 25*math.sin(x*0.015+i*1.3) + 15*math.sin(x*0.04+i*2)
        pts.append((x, base_y-h))
    pts.append((W, H))
    shade = 35 - i*4
    draw.polygon(pts, fill=(shade, max(0,shade-5), max(0,shade-12)))

# ===== 废墟建筑 =====
buildings = [
    (80,420,55,130),(150,440,40,110),(210,400,70,150),
    (310,430,45,120),(380,410,60,140),(470,425,50,125),(540,440,35,110)
]
for bx,by,bw,bh in buildings:
    draw.rectangle([bx,by,bx+bw,by+bh], fill=(28,22,18))
    for wy in range(by+15, by+bh-10, 20):
        for wx in range(bx+8, bx+bw-5, 14):
            if random.random()<0.15:
                draw.rectangle([wx,wy,wx+4,wy+6], fill=(120,80,35))

# ===== 中央光柱 =====
cx = W//2
for r in range(200, 0, -1):
    av = int(80*(1-r/200))
    draw.ellipse([cx-r, int(H*0.35)-r, cx+r, int(H*0.35)+r],
                 fill=(min(255,80+av), min(255,140+av), min(255,60+av//2)))
img2 = img.filter(ImageFilter.GaussianBlur(radius=25))
img = Image.blend(img, img2, 0.3)
draw = ImageDraw.Draw(img)

# ===== 女性剪影 =====
bx = cx+5
bt = 340
draw.ellipse([bx-16,bt,bx+16,bt+32], fill=(15,12,10))
draw.rectangle([bx-5,bt+30,bx+5,bt+42], fill=(15,12,10))
bp = [(bx-5,bt+40),(bx-22,bt+90),(bx-30,bt+160),(bx-35,bt+230),
      (bx-38,bt+300),(bx+38,bt+300),(bx+35,bt+230),(bx+30,bt+160),
      (bx+22,bt+90),(bx+5,bt+40)]
draw.polygon(bp, fill=(15,12,10))
draw.rectangle([bx-28,bt+85,bx-22,bt+180], fill=(15,12,10))
draw.rectangle([bx+22,bt+85,bx+28,bt+180], fill=(15,12,10))

# ===== 脚下灵植 =====
gy = 640
random.seed(42)
for side in [-1,1]:
    for i in range(8):
        px = cx+side*(10+i*18+random.randint(-5,5))
        py = gy+random.randint(-10,10)
        st = py-random.randint(40,80)
        spts = [(px,py)]
        for sy in range(py, st, -5):
            spts.append((px+int(3*math.sin(sy*0.1+i)), sy))
        for sp in range(len(spts)-1):
            draw.line([spts[sp],spts[sp+1]], fill=(25,80,30), width=2)
        for ly in range(st, py, 12):
            lo = int(8*math.sin(ly*0.08+i*0.5))
            lw = random.randint(6,12)
            lh = random.randint(4,8)
            draw.ellipse([px+lo-lw,ly-lh,px+lo+lw,ly+lh],
                         fill=(30+random.randint(0,20),100+random.randint(0,40),35))
        draw.ellipse([spts[-1][0]-5,spts[-1][1]-5,spts[-1][0]+5,spts[-1][1]+5],
                     fill=(180,220,80))

# ===== 世界树幼苗 =====
tx = cx
for ty in range(gy, gy-120, -3):
    w = max(1, int((gy-ty)*0.15))
    draw.line([(tx,ty),(tx,ty+3)], fill=(20,60,25), width=w)
for r in range(35, 0, -1):
    a = int(120*(1-r/35))
    draw.ellipse([tx-r,gy-120-r,tx+r,gy-120+r],
                fill=(min(255,40+a),min(255,180+a),min(255,60+a//2)))
tc = img.crop((tx-50,gy-170,tx+50,gy-70))
tb = tc.filter(ImageFilter.GaussianBlur(radius=12))
img.paste(tb,(tx-50,gy-170))
draw = ImageDraw.Draw(img)

# ===== 种子光纹 =====
for i in range(20):
    ang = i*(2*math.pi/20)
    px = cx+int(120*math.cos(ang))
    py = 180+int(50*math.sin(ang))
    sz = random.randint(2,5)
    draw.ellipse([px-sz,py-sz,px+sz,py+sz], fill=(200,220,100))

# ===== 漂浮孢子 =====
random.seed(88)
for _ in range(40):
    px = random.randint(0,W)
    py = random.randint(200,600)
    sz = random.randint(1,3)
    c = random.randint(150,220)
    draw.ellipse([px-sz,py-sz,px+sz,py+sz], fill=(c,c+20,80))

# ===== 字体 =====
font_paths = [
    "C:/Windows/Fonts/msyhbd.ttc",
    "C:/Windows/Fonts/msyh.ttc",
    "C:/Windows/Fonts/simhei.ttf",
    "C:/Windows/Fonts/simsun.ttc",
]
font_title = None
for fp in font_paths:
    try:
        font_title = ImageFont.truetype(fp, 52)
        font_sub = ImageFont.truetype(fp, 30)
        font_author = ImageFont.truetype(fp, 24)
        font_tag = ImageFont.truetype(fp, 18)
        break
    except:
        continue
if font_title is None:
    font_title = font_sub = font_author = font_tag = ImageFont.load_default()

# ===== 文字绘制函数 =====
def text_glow(draw, text, font, x, y, fill, glow, off=3):
    for dx in range(-off, off+1):
        for dy in range(-off, off+1):
            if dx*dx+dy*dy <= off*off:
                draw.text((x+dx,y+dy), text, font=font, fill=glow)
    draw.text((x,y), text, font=font, fill=fill)

def text_stroke(draw, text, font, x, y, fill, stroke, sw=2):
    for dx in range(-sw, sw+1):
        for dy in range(-sw, sw+1):
            if abs(dx)+abs(dy) <= sw:
                draw.text((x+dx,y+dy), text, font=font, fill=stroke)
    draw.text((x,y), text, font=font, fill=fill)

# ===== 书名 =====
t1 = "末世灵植师"
t2 = "她从废土中醒来"
bb1 = draw.textbbox((0,0), t1, font=font_title)
tw1 = bb1[2]-bb1[0]
bb2 = draw.textbbox((0,0), t2, font=font_sub)
tw2 = bb2[2]-bb2[0]

ty1 = 55
text_glow(draw, t1, font_title, (W-tw1)//2, ty1, (240,255,200), (60,100,30), 3)
ty2 = ty1+65
text_stroke(draw, t2, font_sub, (W-tw2)//2, ty2, (220,240,180), (20,20,15), 2)

# 分隔线
ly = ty2+45
draw.line([(W//2-100,ly),(W//2+100,ly)], fill=(150,180,80), width=1)

# 作者
au = "摩柯 著"
bba = draw.textbbox((0,0), au, font=font_author)
twa = bba[2]-bba[0]
text_stroke(draw, au, font_author, (W-twa)//2, ly+12, (200,210,170), (20,15,10), 1)

# ===== 底部 =====
for y in range(H-80, H):
    t = (y-(H-80))/80
    r = int(20*(1-t)+10*t)
    g = int(15*(1-t)+8*t)
    b = int(10*(1-t)+5*t)
    draw.line([(0,y),(W,y)], fill=(r,g,b))

tags = "废土 · 种田 · 灵植 · 女强 · 双女主"
bbt = draw.textbbox((0,0), tags, font=font_tag)
twt = bbt[2]-bbt[0]
draw.text(((W-twt)//2, H-45), tags, font=font_tag, fill=(120,140,80))

# ===== 边框 =====
bm = 8
draw.rectangle([bm,bm,W-bm,H-bm], outline=(60,80,40), width=2)
draw.rectangle([bm+3,bm+3,W-bm-3,H-bm-3], outline=(100,130,60), width=1)

# ===== 保存 =====
out = r"F:\种田文小说\封面\末世灵植师-封面.png"
os.makedirs(os.path.dirname(out), exist_ok=True)
img.save(out, "PNG")
print("OK", out, img.size, os.path.getsize(out))
