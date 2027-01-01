"""Uniform atlases for RC32.7. The big side panels below the socks are rotated shorts legs."""
import io
import json
from pathlib import Path
import struct
import sys
from PIL import Image, ImageDraw, ImageFont

# IDs are in the same order as the virtual teams. Shirt, shorts, socks, detail,
# shirt number, shorts number. These RGB values are artistic approximations.
W='f6f6f4'
K='16171c'
R='cc1531'
N='102044'
G='08623c'
B='124aaa'
Y='ffd121'
def strip(*colors):
    assert len(colors)==6
    return tuple('#'+c for c in colors)

designs={
 8:('FRA',strip('122344',W,'d7253c','2855a5',W,N),strip(W,W,W,'2052a2',N,N)),
 24:('HRV',strip('d91336',W,W,W,N,N),strip('191e29','131a2c','131a2c','284676',W,W)),
 9:('BEL',strip('bd1632','bd1632','bd1632','eab747','fff1cb','fff1cb'),strip('ffdb40',K,Y,'bd1632',K,Y)),
 5:('ENG',strip(W,'122548',W,'c91430',N,W),strip('bd1330','bd1330','bd1330',W,W,W)),
 45:('BRA',strip('ffdc29','1546b3',W,'128045',G,W),strip('164bb6',W,'164bb6','103f96',W,B)),
 49:('URY',strip('76bfdf',K,'76bfdf',K,K,W),strip(W,W,W,'78c2eb',K,K)),
 50:('ARG',strip(W,K,W,'81c8ec',K,W),strip('1d2026',K,K,'85cff4',W,W)),
 7:('ESP',strip('bc132f','1c3c89','101c3b','ffbe31',Y,Y),strip('d5e6ee','d5e6ee','d5e6ee','f36a38','d73524','d73524')),
 14:('GER',strip(W,K,W,K,K,W),strip('09968a',W,'09968a','065a5b',W,'065a5b')),
 6:('POR',strip('bc1027','bc1027','117944','00603a','efcb68','efcb68'),strip('fafaf8','fafaf8','fafaf8','006640','005c3d','005c3d')),
 44:('COL',strip('ffdb2b',N,'c91c35','c91c35',N,W),strip('1844a0','ef5526','1844a0','fc7038',W,N)),
 40:('MEX',strip('006c47',W,'bc1335','0c9e68',W,G),strip(W,'8c172d',W,'007852','891b31',W)),
 52:('JPN',strip('172955','1c3269','172955','c82a41',W,W),strip('e7e8ec',W,'eceff0','a7b4c0',N,N)),
 53:('KOR',strip('e32037',K,'df1b34',K,W,W),strip(W,W,W,'d9213e',K,K)),
 11:('SUI',strip('d91830',W,'d91830',W,W,R),strip(W,W,W,'d91830',R,R)),
 15:('DEN',strip('bf1231',W,'bf1231',W,W,R),strip(W,R,W,'bf1231',R,W)),
 57:('AUS',strip('ffca18','074e39','ffca18','074e39','074e39',Y),strip('084839','084839','084839','d4f05a','d4f05a','d4f05a')),
 32:('MAR',strip('c71334','026848','c71334','006042',W,W),strip(W,W,W,'bd1433',R,R)),
 55:('IRN',strip(W,W,W,'c30e2c',R,R),strip('cd122a','cd122a','cd122a',W,W,W)),
 46:('PER',strip(W,W,W,'c31532','211f24','211f24'),strip('c21732','c21732','c21732',W,W,W)),
 181:('OL',strip(W,W,W,'14337e',N,N),strip('132349','132349','132349','d72e45',W,W)),
 191:('SLB',strip('c41431',W,'c41431',W,W,R),strip('eeeeef',W,W,'bc1b31',R,R)),
 192:('FCP',strip(W,'10439e',W,'10439e','e63933',W),strip('ffda35','ffda35','ffda35',N,N,N)),
 327:('NAP',strip('189bdb',W,'189bdb',W,W,'1293ca'),strip('253342','253342','253342','22aadd',W,W))
}
ADIDAS={'GER','ARG','JPN','BEL','ESP','COL','MEX','MAR','IRN','OL','SLB'}
NIKE={'POR','BRA','FRA','ENG','HRV','AUS','KOR'}
FRONT=(380,490,645,926)
BACK=(380,38,645,460)
SHIRT_LOGO=(578,575)
LEG_LOGO=(56,821)

def crests(path):
    raw=path.read_bytes()
    assert raw[:4]==b'CRST'
    count=struct.unpack_from('<I',raw,4)[0]
    return {team:Image.open(io.BytesIO(raw[off:off+n])).convert('RGBA')
            for team,off,n in struct.iter_unpack('<III',raw[8:8+count*12])}

def font(size):
    return ImageFont.truetype('DejaVuSans-Bold.ttf',size)

def mix(a,b,k):
    return Image.blend(Image.new('RGB',(1,1),a),Image.new('RGB',(1,1),b),k).getpixel((0,0))

def mark(im,code,xy,col,turn=0):
    tile=Image.new('RGBA',(48,30))
    pen=ImageDraw.Draw(tile)
    if code in NIKE:
        pen.polygon([(4,10),(3,16),(5,20),(9,23),(15,23),(45,8),(14,16),(10,16),(7,14),(7,8)],fill=col)
    elif code in ADIDAS:
        for i in range(3):
            x=15+9*i
            pen.polygon([(x-6-3*i,16-i*5),(x-3*i,12-i*5),(x+7,24),(x,24)],fill=col)
    elif code=='PER':
        for r in (9,5):pen.line([(24-2*r,15),(24,15-r),(24+2*r,15),(24,15+r),(24-2*r,15)],fill=col,width=2)
    elif code in ('URY','SUI'):
        pen.polygon([(3,21),(9,16),(12,12),(23,12),(32,8),(38,4),(42,6),(38,11),(31,12),(23,19),(16,18),(11,22)],fill=col)
        pen.arc((4,3,24,16),110,270,fill=col,width=2)
    elif code=='DEN':
        for y in (6,13):pen.line([(11,y),(24,y+5),(37,y)],fill=col,width=3)
    else:
        pen.text((24,15),'NB' if code=='FCP' else 'Kappa',anchor='mm',font=font(12),fill=col)
    tile=tile.rotate(turn,expand=True)
    im.paste(tile,(xy[0]-tile.width//2,xy[1]-tile.height//2),tile)

def kit(folder,code,style,slot,crest):
    import numpy as np
    c,short,sock,trim,ink,legink=style
    home=slot=='home'
    sleeve=c
    if home:sleeve={'FRA':'#22539a','POR':'#a80b22','DEN':'#980a28','AUS':'#efad17'}.get(code,c)
    im=Image.new('RGB',(1024,1024),c)
    d=ImageDraw.Draw(im)
    def logo(xy,size,turn=0):
        a=crest.copy()
        a.thumbnail((size,size),Image.Resampling.LANCZOS)
        a=a.rotate(turn,expand=True)
        im.paste(a,(xy[0]-a.width//2,xy[1]-a.height//2),a)
    # RC32.7 u0351 and u5065: upper side panels are arms. Narrow inner
    # extensions continue the sleeve below the top of the sock.
    for x in (0,676):
        d.rectangle((x,62,x+347,345),fill=sleeve)
        d.rectangle((246 if x==0 else 645,345,379 if x==0 else 777,603),fill=sleeve)
        if code=='HRV':
            for j in range(4):
                for i in range(5):
                    if (i+j)%2:d.rectangle((x+i*70,65+j*70,x+i*70+69,134+j*70),fill=trim)
        if code in NIKE and code!='HRV':
            thread=mix(sleeve,trim if code in ('FRA','AUS') else ink,.095)
            for y in range(101,291,5):
                for pos in range(6):
                    a=x+pos*58
                    d.line([(a,y),(a+23,y-4),(a+43,y+3),(a+57,y)],fill=thread,width=2)
        if code=='DEN':
            for i in range(6):
                n=x+103+24*i
                d.line([(n-10,152),(n,169),(n+10,152)],fill=trim,width=6)
        if code in ADIDAS:
            accent=trim if code in ('OL','GER','ESP','IRN','SLB') else ink
            for j in range(3):
                yy=319+10*j
                d.line((x+100,yy,x+303,yy),fill=accent,width=5)
        if code in ('BRA','SLB','IRN','SUI','DEN','MAR'):
            edge=10 if not x else 1013
            d.line((edge,85,edge,304),fill=trim,width=8)
    # Socks and both leg panels. Markings on the shorts rotate in UV space.
    for left in (True,False):
        x=0 if left else 800
        d.rectangle((x,355,x+223,604),fill=sock)
        sockink=ink if sock==c else (legink if sock==short else trim)
        if code=='POR':sockink='#f0ce72' if home else trim
        for j in range(365,595,6):
            d.line((x,j,x+223,j),fill=mix(sock,sockink,.047),width=2)
        if code in ADIDAS or code=='DEN':
            for j in (365,377,389):d.rectangle((x,j,x+223,j+5),fill=sockink)
        elif code in ('POR','FRA','BRA','ENG','HRV','KOR','AUS'):
            stripe=c if home else trim
            d.rectangle((x+142,356,x+164,582),fill=stripe)
            d.line((x+153,359,x+153,580),fill=mix(stripe,sock,.24),width=5)
        mark(im,code,(x+57,474),sockink)
        d.text((x+154,464),code,anchor='mm',fill=sockink,font=font(13))
        x=0 if left else 694
        d.rectangle((x,605,x+329,1003),fill=short)
        outer=14 if left else 1009
        d.line((outer,611,outer,992),fill=mix(short,legink,.13),width=4)
        if code in ADIDAS:
            for y in (752,766,780):
                d.rectangle((x+1,y,x+328,y+6),fill=legink)
        elif code in NIKE:
            seam=316 if left else 707
            tape=trim if code in ('POR','BRA','FRA') else mix(short,legink,.2)
            d.line((seam,616,seam,967),fill=tape,width=8)
            d.rectangle((seam-9,616,seam+9,637),fill=tape)
        elif code in ('PER','SUI','URY','FCP','NAP','DEN'):
            d.line((x,767,x+329,767),fill=legink,width=6)
    logo(LEG_LOGO,49,-90)
    mark(im,code,(969,722),legink,-90)
    # Full-width captain armband is its own material on the upper left.
    d.rectangle((0,0,255,62),fill='#24375c')
    d.rectangle((0,5,255,8),fill='#d9c494')
    d.rectangle((0,54,255,57),fill='#d9c494')
    d.text((128,30),'C',anchor='mm',font=font(39),fill='white')
    for back in (True,False):
        panel=Image.new('RGB',(266,435),c)
        g=ImageDraw.Draw(panel)
        if code=='HRV':
            for i in range(5):
                for j in range(8):
                    if (i+j)%2:g.rectangle((i*54,j*55,i*54+53,j*55+54),fill=trim)
            if back:g.rectangle((36,40,229,320),fill=c)
        if (code in ('ARG','FCP') and home):
            for x in (0,106,212):g.rectangle((x,0,x+53,434),fill=trim)
            if back:g.rectangle((26,39,239,312),fill=c)
        if code=='PER':
            g.line((-20,387,282,10) if not back else (-20,10,282,387),fill=trim,width=64)
        if not back:
            if code=='POR' and not home:
                for y in range(45,340,15):
                    for x in range(9,266,15):
                        if (x+y)%7 in (0,2,3):continue
                        col=mix(c,'#c1263c' if (x+2*y)%11<4 else trim,.20 if y<264 else .1)
                        g.line((x-4,y,x+4,y),fill=col,width=2)
                        g.line((x,y-4,x,y+4),fill=col,width=2)
            elif code=='BEL' and home:
                for x in range(0,333,67):
                    g.polygon([(x-34,139),(x,91),(x+34,139),(x,187)],fill='#241a24')
                    g.line([(x-34,139),(x,91),(x+34,139),(x,187),(x-34,139)],fill=trim,width=4)
            elif code=='GER':
                for y in range(17,82,6):
                    g.line([(0,y+46),(54,y),(133,y+59),(210,y),(266,y+46)],fill=mix(trim,c,y/140),width=4)
            elif code in ('ESP','COL') and home:
                for x in (0,265) if code=='COL' else (265,):
                    for y in range(60,303,54):
                        j=-1 if x else 1
                        if code=='COL':
                            g.polygon([(x,y),(x+j*72,y+65),(x,y+31)],fill='#142453')
                            g.line([(x,y+33),(x+j*61,y+84)],fill=trim,width=7)
                        else:
                            g.polygon([(x,y),(x+j*46,y+51),(x,y+97)],fill='#433684')
                            g.line([(x+j*49,y+28),(x+j*22,y+55),(x+j*49,y+82)],fill=trim,width=5)
            elif code=='ENG' and not home:
                for x in range(106,166,4):g.line((x,0,x,434),fill=mix(c,ink,.09),width=2)
                for y in range(112,172,4):g.line((0,y,265,y),fill=mix(c,ink,.09),width=2)
            elif code=='MEX' and not home:
                g.rectangle((0,120,265,133),fill=trim)
                g.rectangle((0,136,265,149),fill='#a5213d')
            elif code in ('MEX','ARG'):
                for j in range(8):
                    for x,k in [(0,1),(265,-1)]:
                        g.line((x,100+12*j,x+k*76,160+12*j),fill=trim,width=5)
            elif code=='OL':
                g.rectangle((0,119,265,133),fill=trim)
                g.rectangle((0,134,265,143),fill='#d71f31')
            elif code=='JPN' and home:
                for x in range(9,265,13):
                    for y in range(18+(x%3)*6,415,21):g.line((x,y,x+2,y+7),fill=mix(c,ink,.5),width=2)
            elif code=='FRA' and not home or code=='KOR' and not home:
                for y in range(23,416,18):
                    for x in range(y%19,265,21):
                        g.line((x,y,x+3,y+3),fill='#d83246' if (x*y)%5 else '#3862ad',width=2)
            elif code in ('URY','SUI','BRA','COL','ESP','AUS','JPN','NAP','DEN','BEL'):
                for y in range(14,419,12):
                    for x in range((y//12)%2*14,265,28):
                        g.line([(x,y),(x+14,y-6),(x+28,y)],fill=mix(c,ink,.055),width=3)
        if back:
            im.paste(panel.rotate(180),(379,25))
        else:im.paste(panel,(379,490))
    collar=trim if code in ('BRA','POR','JPN','MAR','SLB','DEN','IRN','PER') else mix(c,ink,.17)
    d.arc((456,454,568,515),0,180,fill=collar,width=7)
    d.rectangle((504,421,520,484),fill=collar)
    logo(SHIRT_LOGO,48)
    mark(im,code,(444,577),ink)
    if code=='POR':
        # Small champions' shield between manufacturer and federation marks.
        d.polygon([(500,553),(524,553),(522,578),(512,584),(502,578)],fill='#b48c44',outline='#eed38a',width=2)
        d.ellipse((507,559,517,569),outline='white',width=2)
        d.text((512,574),'16',anchor='mm',fill='white',font=font(7))
    if code in ('SLB','OL','NAP','FCP'):
        sponsor={'OL':'HYUNDAI','SLB':'Fly Emirates','NAP':'Lete','FCP':'MEO'}[code]
        if code=='NAP':d.rounded_rectangle((444,613,580,664),7,fill='#bd172f')
        d.text((512,638),sponsor,fill='white' if code=='NAP' else ink,anchor='mm',font=font(27))
    y,x=np.ogrid[:1024,:1024]
    v=1+.011*np.sin(x*.53+y*.013)+.009*np.cos(y*.43-x*.035)+.014*np.cos(x*.067+y*.013)
    im=Image.fromarray(np.clip(np.asarray(im)*v[:,:,None],0,255).astype('uint8'))
    folder.mkdir(parents=True,exist_ok=True)
    im.save(folder/(slot+'.png'))
    return dict(numbers=ink,leg_numbers=legink,shorts=short,socks=sock,body=c,sleeves=sleeve,trim=trim)
if __name__=='__main__':
    root=Path(sys.argv[1])
    source=crests(Path(sys.argv[2])/'cup-crests/crests.bin')
    for i,(tid,(code,home,away)) in enumerate(designs.items(),5151):
        f=root/str(i)
        for slot,style in [('home',home),('away',away)]:
            opts=kit(f,code,style,slot,source[tid])
            (f/(slot+'.json')).write_text(json.dumps(opts))
