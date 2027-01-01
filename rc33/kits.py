"""Draw original, era-inspired texture panels and build them with the project's kit builder."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import sys,json
# Codes: shirt / shorts / socks / accent / decoration / number ink.
designs={
8:('FRA','NWRBsw','WWWNfn'),24:('HRV','RWWWhn','KNNBhw'),9:('BEL','RRRYaw','YKKRar'),5:('ENG','WNWRpn','RRRWxw'),
45:('BRA','YBWGpg','BWBBdw'),49:('URY','SKSKpk','WWWSdn'),50:('ARG','WKWSvn','KKKSdw'),7:('ESP','RBNYry','SWNOdn'),
14:('GER','WKWWzk','GWWGdw'),6:('POR','RRGYpw','WWWRgn'),44:('COL','YNRYrn','BWBOdw'),40:('MEX','GWRWdw','WWWRgn'),
52:('JPN','NBNWiw','WWSRgn'),53:('KOR','RKRRpw','WWWRfn'),11:('SUI','RWRWdw','WWWRpr'),15:('DEN','RWRWsw','WWWRsr'),
57:('AUS','YGYGpg','GGGYpy'),32:('MAR','RRWGpw','WWWRpg'),55:('IRN','WWWKpn','RRRWpw'),46:('PER','WWWRbk','RRRWbw'),
181:('OL','WWWNpn','NNNRsw'),191:('SLB','RWRWpw','WWWRpr'),192:('FCP','WBWBvn','YYYYpn'),327:('NAP','SWSWdw','KKKSdw')}
palette=dict(W='#f6f6f3',N='#102142',B='#1651ad',G='#00734b',R='#c21b31',K='#161822',Y='#ffdc38',O='#fa7328',S='#78c9ec',Q='#9ba3af')
def crests(path):
    import io,struct
    raw=path.read_bytes()
    assert raw[:4]==b'CRST'
    count=struct.unpack_from('<I',raw,4)[0]
    return {team:Image.open(io.BytesIO(raw[off:off+n])).convert('RGBA')
            for team,off,n in struct.iter_unpack('<III',raw[8:8+count*12])}

def kit(folder,code,style,slot,crest):
    import numpy as np
    b,p,s,t,m,num=style
    c,short,sock,trim,ink=[palette[x.upper()] for x in (b,p,s,t,num)]
    home=slot=='home'
    sleeve=trim if m=='s' else c
    if code=='POR':
        trim="#12613d"
        c=short='#c00b20' if home else '#fafafa'
        sock='#14743e' if home else '#fbfbfb'
        sleeve='#a40920' if home else '#f2f3f0'
        ink='#edcd73' if home else '#1b614a'
    if code=="HRV" and not home:sleeve='#111825'
    if code=='FRA' and home:sleeve='#184997'
    if code=='BRA' and home:sleeve='#ffda26'
    if code=='ENG' and home:sleeve='#f2f2f0'
    im=Image.new('RGB',(1024,1024),c);d=ImageDraw.Draw(im)
    def mix(a,b,k):
        return Image.blend(Image.new('RGB',(1,1),a),Image.new('RGB',(1,1),b),k).getpixel((0,0))
    def logo(x,y,size):
        a=crest.copy();a.thumbnail((size,size),Image.Resampling.LANCZOS)
        im.paste(a,(x-a.width//2,y-a.height//2),a)
    # UV atlas. Front and rear are stacked, boots and gloves use separate materials.
    for x in (0,694):
        d.rectangle((x,0,x+329,548),fill=sleeve)
        if code=='HRV':
            for i in range(6):
                for j in range(9):
                    if (i+j)%2:
                        d.rectangle((x+i*62,j*62,x+min(i*62+61,329),min(j*62+61,547)),fill=trim)
        for j in range(10,540,9):
            d.line((x,j,x+95,j+8,x+222,j-7,x+327,j),fill=mix(sleeve,ink,.055),width=3)
        for y in (116,359):
            d.rectangle((x+20,y,x+308,y+9),fill=mix(sleeve,trim,.48))
        if code in ('GER','ARG','ESP','BEL','JPN','COL','MEX','FCP'):
            for j in range(3):d.line((x+123+j*22,0,x+123+j*22,100),fill=ink,width=9)
        d.rectangle((x,548,x+329,763),fill=sock)
        d.rectangle((x,764,x+329,1023),fill=short)
        d.line((x+33,772,x+33,1023),fill=mix(short,trim,.45),width=6)
        for j in range(555,753,7):d.line((x,j,x+329,j),fill=mix(sock,ink,.045),width=2)
        d.line((x+181,548,x+181,763),fill=mix(sock,c,.6),width=21)
        d.line((x+175,674,x+183,699,x+189,645),fill=ink,width=4)
    for x in (328,660):
        d.rectangle((x,0,x+35,764),fill=mix(c,sleeve,.55))
    d.rectangle((330,764,694,1024),fill=short)
    logo(399,956,53)
    for back in (False,True):
        a=Image.new('RGB',(306,382),c);g=ImageDraw.Draw(a)
        if m=='h':
            for y in range(7):
                for x in range(5):
                    if (x+y)%2:g.rectangle((x*62,y*62,x*62+61,y*62+61),fill=trim)
        elif m=='v':
            for x in (0,122,244):g.rectangle((x,0,x+61,381),fill=trim)
        elif m=='b':g.line((-25,360,331,-15),fill=trim,width=77)
        elif not back:
            shade=mix(c,ink,.1)
            if code=='POR' and not home:
                for y in range(52,334,24):
                    for x in range(12,306,24):
                        if (x+y)%5 in (0,2):continue
                        fill=mix(c,palette['R' if x<150 else 'G'],.23 if y<210 else .13)
                        g.line((x-4,y,x+4,y),fill=fill,width=2)
                        g.line((x,y-4,x,y+4),fill=fill,width=2)
            elif m=='a':
                for x in range(-6,346,78):
                    g.polygon([(x-39,133),(x,78),(x+39,133),(x,188)],fill=palette['K'])
                    g.line([(x-39,133),(x,78),(x+39,133),(x,188),(x-39,133)],fill=trim,width=6)
            elif m=='z':
                for y in range(12,75,8):g.line([(0,y+55),(65,y),(153,y+64),(241,y),(306,y+55)],fill=ink,width=4)
            elif m=='r':
                for x in (0,305) if code=='COL' else (305,):
                    for y in range(62,248,59):g.polygon([(x,y),(x+87 if not x else x-87,y+73),(x,y+45)],fill=trim)
            elif m=='x':
                for x in range(120,187,6):g.line((x,0,x,382),fill=shade,width=3)
                for y in range(125,192,6):g.line((0,y,306,y),fill=shade,width=3)
            elif m in 'ifdg':
                for y in range(16,382,19):
                    for x in range(y%13,306,22):
                        g.line((x,y,x+(1 if m=='i' else 9),y+7),fill=shade if m!='f' else palette['R' if x%5 else 'B'],width=2)
        g.arc((106,-26,200,25),0,180,fill=trim,width=6)
        if back:im.paste(a.rotate(180),(359,0))
        else:im.paste(a,(359,382))
    d.rectangle((501,381,521,409),fill=trim)
    if code=="POR":d.rectangle((667,0,692,231),fill=trim)
    logo(578,466,55)
    d.line((420,458,427,464,454,454),fill=ink,width=5)
    if code in ('SLB','OL','NAP','FCP'):
        sponsor={'OL':'HYUNDAI','SLB':'Fly Emirates','NAP':'Lete','FCP':'MEO'}[code]
        if code=='NAP':d.rounded_rectangle((444,507,580,550),6,fill='#bc1723')
        d.text((512,529),sponsor,fill='white' if code=='NAP' else ink,anchor='mm',font=ImageFont.truetype('DejaVuSans-Bold.ttf',25))
    # Uniform ribbing, seams and subtle folds are drawn into the UV panels.
    y,x=np.ogrid[:1024,:1024]
    v=1+0.013*np.sin(x*.53+y*.013)+.012*np.cos(y*.43-x*.035)+.02*np.cos(x*.067+y*.013)
    im=Image.fromarray(np.clip(np.asarray(im)*v[:,:,None],0,255).astype('uint8'))
    folder.mkdir(parents=True,exist_ok=True)
    im.save(folder/(slot+'.png'))
    return dict(numbers=ink,shorts=short,socks=sock,body=c,sleeves=sleeve,trim=trim)
if __name__=='__main__':
    root=Path(sys.argv[1])
    source=crests(Path(sys.argv[2])/'cup-crests/crests.bin')
    for i,(tid,(code,home,away)) in enumerate(designs.items(),5151):
        f=root/str(i)
        for slot,style in [('home',home),('away',away)]:
            opts=kit(f,code,style,slot,source[tid])
            (f/(slot+'.json')).write_text(json.dumps(opts))
