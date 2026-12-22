import random, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'fonts')+'/'
def oswald(size, w='Bold'):
    f=ImageFont.truetype(F+'Oswald.ttf', size)
    try: f.set_variation_by_name(w)
    except Exception: pass
    return f
serif=lambda s: ImageFont.truetype(F+'PTSerif-Italic.ttf', s)
RED=(178,28,32)

def background(w,h,seed=1):
    random.seed(seed)
    img=Image.new('RGB',(w,h),(14,14,16))
    # vignette glow
    glow=Image.new('L',(w,h),0); g=ImageDraw.Draw(glow)
    g.ellipse([w*0.15,h*0.05,w*0.85,h*0.95],fill=70)
    glow=glow.filter(ImageFilter.GaussianBlur(min(w,h)//4))
    warm=Image.new('RGB',(w,h),(60,52,48))
    img=Image.composite(warm,img,glow)
    # grain
    noise=Image.effect_noise((w,h),28).convert('RGB')
    img=Image.blend(img,noise,0.06)
    return img

def fingerprint(draw,cx,cy,r,col,width):
    for i in range(14):
        rr=r*(0.25+i*0.055)
        a0=random.randint(0,40); a1=random.randint(300,350)
        draw.arc([cx-rr,cy-rr*1.25,cx+rr,cy+rr*1.25],a0,a1,fill=col,width=width)

def ctext(d,xy,txt,font,fill,anchor='mm',spacing=0):
    d.text(xy,txt,font=font,fill=fill,anchor=anchor)

def avatar(name1,name2,fn):
    S=1000
    img=background(S,S,3); d=ImageDraw.Draw(img,'RGBA')
    fingerprint(d,S*0.5,S*0.47,430,(255,255,255,18),6)
    ctext(d,(S/2,S*0.40),name1,oswald(250),(236,232,225))
    d.rectangle([S*0.18,S*0.555,S*0.82,S*0.575],fill=RED)
    ctext(d,(S/2,S*0.68),name2,oswald(150),RED)
    img.save(fn)

def banner(name,sub,fn):
    W,H=2560,1440
    img=background(W,H,5); d=ImageDraw.Draw(img,'RGBA')
    fingerprint(d,W*0.5,H*0.5,700,(255,255,255,12),8)
    ctext(d,(W/2,H*0.455),name,oswald(210),(236,232,225))
    d.rectangle([W*0.36,H*0.545,W*0.64,H*0.553],fill=RED)
    ctext(d,(W/2,H*0.60),sub,serif(54),(200,195,188))
    # stamp
    st=Image.new('RGBA',(520,160),(0,0,0,0)); sd=ImageDraw.Draw(st)
    sd.rounded_rectangle([6,6,514,154],18,outline=RED+(210,),width=8)
    sd.text((260,80),'СПРАВУ ВІДКРИТО',font=oswald(54),fill=RED+(210,),anchor='mm')
    st=st.rotate(-8,expand=True,resample=Image.BICUBIC)
    img.paste(st,(int(W*0.70),int(H*0.235)),st)
    img.save(fn)

avatar('ТЕМНА','СПРАВА','kanal/avatar_temna_sprava.png')
banner('ТЕМНА СПРАВА','Таємниці, аферисти та нерозкриті справи — нове відео щодня','kanal/banner_temna_sprava.png')
