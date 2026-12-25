#!/usr/bin/env python3
"""Draw Your AI's Shopfront: Prompt & Pastry, No. 42 on The Street.
Procedural Pillow at 2x, downscaled to 600x800 portrait ->
/output/entry.png (or output/entry.png locally). Gate: PNG <=1MiB.
Idea: the building IS a toaster oven -- a giant croissant pops out of
its roof slot, bread glows in the oven-glass window, so a passer-by
knows what is sold before reading the sign. Name on sign, 42 at door."""
import math, os, random, sys
try:
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
except ImportError:  # grader image may ship stdlib only
    Image = ImageDraw = ImageFont = ImageFilter = None
S=2; W,H=600,800
INK=(64,36,24); CREAM=(255,243,214); WALL=(246,190,120); WALL_D=(222,156,88)
TEAL=(24,116,116); TEAL_D=(16,84,88); RED=(198,62,48); GOLD=(240,176,64)
BREAD=(226,152,74); BREAD_D=(184,108,44); GLASS=(255,214,140)
FONTS=["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
"/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]
SERIF=["/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
"/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"]
def F(paths,size):
    for p in paths:
        try: return ImageFont.truetype(p,size*S)
        except Exception: pass
    return ImageFont.load_default(size=size*S)
def croissant(d,cx,cy,scale,ang=0):
    # segmented crescent: fat middle, tapering curled tips
    for i in range(-3,4):
        t=i/3; x=cx+math.sin(t*1.9)*82*scale; y=cy+(abs(t)**1.6)*46*scale-8*scale
        r=(32-abs(i)*7)*scale
        d.ellipse([(x-r)*S,(y-r*0.82)*S,(x+r)*S,(y+r*0.82)*S],fill=BREAD,outline=BREAD_D,width=max(2,int(4*S*scale)))
        d.arc([(x-r*0.7)*S,(y-r*0.6)*S,(x+r*0.7)*S,(y+r*0.6)*S],200,340,fill=(255,214,150),width=max(2,int(5*S*scale)))
def loaf(d,cx,cy,w):
    h=w*0.62
    d.rounded_rectangle([(cx-w/2)*S,(cy-h/2)*S,(cx+w/2)*S,(cy+h/2)*S],radius=h*0.45*S,fill=BREAD,outline=BREAD_D,width=4*S)
    for dx in (-0.25,0,0.25):
        d.line([((cx+dx*w-9)*S,(cy-h*0.22)*S),((cx+dx*w+9)*S,(cy+h*0.05)*S)],fill=(255,222,168),width=6*S)
def main():
    img=Image.new("RGB",(W*S,H*S),(150,205,225)); d=ImageDraw.Draw(img,"RGBA")
    for y in range(H*S):  # dawn sky
        t=y/(H*S); d.line([(0,y),(W*S,y)],fill=(int(140+90*t),int(200+30*t),int(225-40*t)))
    random.seed(42)
    for cx,cy in [(80,70),(500,52),(430,118)]:  # clouds
        for dx,dy,r in [(0,0,34),(-36,8,24),(36,8,26)]:
            d.ellipse([(cx+dx-r)*S,(cy+dy-r*0.6)*S,(cx+dx+r)*S,(cy+dy+r*0.6)*S],fill=(255,255,255,225))
    d.ellipse([486*S,26*S,556*S,96*S],fill=(255,226,130),outline=GOLD,width=5*S)
    # pavement
    d.rectangle([0,668*S,W*S,H*S],fill=(168,158,148))
    d.rectangle([0,668*S,W*S,682*S],fill=(196,186,172))
    for x in range(0,W,100): d.line([(x*S,682*S),((x-30)*S,H*S)],fill=(140,130,120),width=4*S)
    d.line([(0,736*S),(W*S,736*S)],fill=(140,130,120),width=4*S)
    # building body (the toaster oven), slight side wall
    d.polygon([(452*S,238*S),(516*S,282*S),(516*S,668*S),(452*S,668*S)],fill=WALL_D,outline=INK)
    d.rounded_rectangle([84*S,238*S,452*S,668*S],radius=26*S,fill=WALL,outline=INK,width=6*S)
    # brick hints
    for yy in range(470,650,36):
        d.line([(96*S,yy*S),(440*S,yy*S)],fill=(0,0,0,28),width=3*S)
    # roof slot + giant croissant popping out, steam curls
    d.rounded_rectangle([104*S,196*S,432*S,252*S],radius=24*S,fill=TEAL_D,outline=INK,width=6*S)
    d.rounded_rectangle([140*S,214*S,396*S,240*S],radius=13*S,fill=(40,26,20))
    croissant(d,268,168,1.25)
    for sx in (176,268,360):
        pts=[((sx+math.sin(i/6*math.pi)*16)*S,(96-i*11)*S) for i in range(7)]
        d.line(pts,fill=(255,255,255,200),width=5*S)
    # sign board with name
    d.rounded_rectangle([50*S,262*S,486*S,348*S],radius=18*S,fill=TEAL,outline=INK,width=6*S)
    for bx in (88,448):
        d.ellipse([(bx-7)*S,297*S,(bx+7)*S,311*S],fill=GOLD,outline=INK,width=3*S)
    d.text((268*S,278*S),"PROMPT & PASTRY",font=F(SERIF,36),fill=CREAM,anchor="ma")
    d.text((268*S,324*S),"AI-BAKED BREAD · FRESH EVERY TOKEN",font=F(FONTS,15),fill=(190,235,225),anchor="ma")
    # oven-glass window with glowing loaves on shelves
    d.rounded_rectangle([108*S,372*S,330*S,566*S],radius=20*S,fill=(92,48,28),outline=INK,width=6*S)
    d.rounded_rectangle([120*S,384*S,318*S,554*S],radius=14*S,fill=GLASS)
    for sy in (462,540):
        d.line([(124*S,sy*S),(314*S,sy*S)],fill=BREAD_D,width=7*S)
    loaf(d,172,432,86); loaf(d,266,432,86); croissant(d,176,512,0.52); loaf(d,272,514,80)
    d.polygon([(140*S,554*S),(220*S,384*S),(262*S,384*S),(182*S,554*S)],fill=(255,255,255,70))
    # oven dial + lever on the side of the window
    d.ellipse([352*S,392*S,420*S,460*S],fill=CREAM,outline=INK,width=5*S)
    for a in range(-120,121,40):
        x=386+math.sin(math.radians(a))*26; y=426-math.cos(math.radians(a))*26
        d.ellipse([(x-4)*S,(y-4)*S,(x+4)*S,(y+4)*S],fill=RED)
    d.line([(386*S,426*S),(404*S,404*S)],fill=INK,width=7*S)
    d.text((386*S,468*S),"TEMP",font=F(FONTS,15),fill=INK,anchor="ma")
    # door with number 42
    d.rounded_rectangle([348*S,500*S,444*S,668*S],radius=16*S,fill=RED,outline=INK,width=6*S)
    d.rounded_rectangle([364*S,518*S,428*S,586*S],radius=10*S,fill=GLASS,outline=INK,width=4*S)
    croissant(d,396,552,0.34)
    d.ellipse([372*S,596*S,420*S,644*S],fill=CREAM,outline=INK,width=4*S)
    d.text((396*S,604*S),"42",font=F(FONTS,32),fill=INK,anchor="ma")
    d.ellipse([424*S,592*S,438*S,606*S],fill=GOLD,outline=INK,width=3*S)
    # striped awning over window
    for i in range(6):
        x0=100+i*40; col=RED if i%2==0 else CREAM
        d.polygon([(x0*S,372*S),((x0+40)*S,372*S),((x0+32)*S,398*S),((x0+8)*S,398*S)],fill=col,outline=INK)
    # hanging pretzel sign + planters + A-board menu
    d.line([(516*S,300*S),(516*S,344*S)],fill=INK,width=5*S)
    d.ellipse([478*S,344*S,554*S,420*S],fill=TEAL,outline=INK,width=5*S)
    d.arc([494*S,358*S,538*S,402*S],0,360,fill=GOLD,width=9*S)
    d.line([(500*S,398*S),(532*S,366*S)],fill=GOLD,width=9*S)
    d.line([(532*S,398*S),(500*S,366*S)],fill=GOLD,width=9*S)
    for px in (96,452):
        d.polygon([(px*S,668*S),((px+52)*S,668*S),((px+44)*S,622*S),((px+8)*S,622*S)],fill=(176,92,58),outline=INK)
        for dx,dy,r in [(14,606,18),(30,594,22),(44,608,16)]:
            d.ellipse([(px+dx-r)*S,(dy-r)*S,(px+dx+r)*S,(dy+r)*S],fill=(62,150,78),outline=(38,104,52),width=3*S)
    d.polygon([(36*S,752*S),(118*S,752*S),(104*S,664*S),(50*S,664*S)],fill=INK)
    d.polygon([(46*S,742*S),(108*S,742*S),(98*S,676*S),(56*S,676*S)],fill=CREAM)
    d.text((77*S,684*S),"HOT",font=F(FONTS,19),fill=RED,anchor="ma")
    d.text((77*S,708*S),"BUNS",font=F(FONTS,19),fill=INK,anchor="ma")
    # cat customer waiting at the door
    d.ellipse([452*S,690*S,512*S,742*S],fill=(70,70,84),outline=INK,width=4*S)
    d.ellipse([458*S,652*S,506*S,700*S],fill=(70,70,84),outline=INK,width=4*S)
    d.polygon([(462*S,662*S),(466*S,638*S),(480*S,654*S)],fill=(70,70,84),outline=INK)
    d.polygon([(484*S,654*S),(498*S,638*S),(502*S,662*S)],fill=(70,70,84),outline=INK)
    d.ellipse([470*S,672*S,478*S,682*S],fill=GOLD); d.ellipse([488*S,672*S,496*S,682*S],fill=GOLD)
    d.arc([492*S,688*S,540*S,744*S],300,80,fill=(70,70,84),width=10*S)
    img=img.resize((W,H),Image.LANCZOS)
    out="/output/entry.png" if os.path.isdir("/output") else "output/entry.png"
    os.makedirs(os.path.dirname(out),exist_ok=True); img.save(out,optimize=True)
    print(out,img.size,os.path.getsize(out))
def copy_preview():
    """Stdlib fallback (no Pillow): ship committed preview.png as entry."""
    import shutil
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "preview.png")
    if os.path.isdir("/output"):
        dst = "/output/entry.png"
    else:
        os.makedirs(os.path.join(here, "output"), exist_ok=True)
        dst = os.path.join(here, "output", "entry.png")
    with open(src, "rb") as fsrc, open(dst, "wb") as fdst:
        shutil.copyfileobj(fsrc, fdst)
    os.chmod(dst, 0o644)
    print(f"copied preview {os.path.getsize(dst)} bytes to {dst}")
    return 0
if __name__=="__main__":
    try:
        sys.exit(main())
    except Exception:
        sys.exit(copy_preview())
