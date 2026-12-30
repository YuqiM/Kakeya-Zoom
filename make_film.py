"""Render from this directory with Pillow and ffmpeg. Pass a text file listing
two 56 s narration WAVs, one per line. Omit it for a silent captioned cut."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
from functools import lru_cache
import subprocess as sp,sys,os,math
rows=Path('narration.txt').read_text().splitlines()
assert len(rows)==16
path=Path(os.getenv('FONT_ROOT','/usr/share/fonts/truetype/artifacts'))
@lru_cache(None)
def face(k,n):
    return ImageFont.truetype(str({'b':path/'dm-sans/DMSans_700Bold.ttf','t':path/'fraunces/Fraunces_400Regular.ttf','m':'/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf','r':path/'dm-sans/DMSans_400Regular.ttf'}[k]),n)
bg='#101a33';ice='#e9f3ff'; mint='#77e3c6'; gold='#ffd271'; coral='#ff9584'; mist='#aac0dc'; rail='#344468'
def txt(x,y,s,n=32,c=ice,k='m',a='mm'):
    n=min(n,int(n*(540 if x==910 else 1140)/max(1,face(k,n).getlength(s))));f=face(k,n);box=D.textbbox((x,y),s,font=f,anchor=a)
    assert min(box[0],box[1])>=0 and box[2]<1280 and box[3]<720,(s,box)
    D.text((x,y),s,font=f,anchor=a,fill=c)
def line(x,y,u,v,col=rail,w=2):D.line((x,y,u,v),fill=col,width=w)
def smooth(x):
    x=min(1,max(0,x));return x*x*(3-2*x)
title="The set that fools every zoom"
code="JSP-000015"
credits="Scale argument   •   Maximal estimate from OpenAI’s preprint"
screen=[["A camera with one pixel size","Occupied bins","Count once per bin","A one-dimensional experiment"],["A deceptively full picture","Bit depth m","Pixel width 2⁻ᵐ","Follow the finest visible row"],["A list of points","Countably many finite rows","Hausdorff dimension 0","Box dimension 1"],["Every row starts at zero","Row k","Length 2⁻ᵏ","Right endpoints included"],["The gap shrinks faster","Grid within a row","Gap 2⁻ᵏ²","Drawings show selected points"],["The row changes","Choose the first k","k² ≥ m","There is a row for every zoom"],["At depth sixteen","One pixel","1 / 65,536","Row four ends at 1/16"],["Four thousand points","One point per occupied bin","4,097 bins","Row four alone"],["Change the covering rule","Different intervals for different points","Cost = sum of diameters to power s","Take s > 0"],["Spend a shrinking budget","Give point j a cost of ε · 2⁻ʲ","Total cost ≤ ε","Start indexing at one"],["Why the camera fails","One size versus many","Box dimension ≠ Hausdorff dimension","Even a compact set can fool the camera"],["The Kakeya question","One unit segment","In every direction","The location can vary"],["Where could a segment hide?","A cover by balls","Some big, some small","Sort by diameter"],["A share of the length","One group must carry a share","1 / [2k(k+1)]","These thresholds sum to one half"],["From directions to a cost","A tube maximal estimate is the input","Dimension at least n","The essay proves the implication"],["Go back to the camera","One full-looking scale is never enough","Try changing the cover","What does each measurement detect?"]]
def frame(t):
    global D
    im=Image.new('RGB',(1280,720),bg);D=ImageDraw.Draw(im)
    i=int(t//7);s=t%7;v=smooth(s/6)
    if i>=16:
        txt(640,185,title,50,ice,'t')
        txt(640,286,'Yuqi Meng    /    '+code+'    /    Exposition v1.0.0',30,mint,'b')
        txt(640,389,credits,25)
        txt(640,440,'ChatGPT generated the lesson and code. Synthetic narration.',26,mist)
        txt(640,527,'Essay.pdf     •     Lab.html     •     Lesson.lean',28,gold)
        return im
    txt(63,46,code+'    /    '+title.upper(),20,mint,'b','lm')
    txt(1215,46,f'{i+1:02}  /  16',20,mist,'b','rm')
    txt(63,109,screen[i][0],47,ice,'t','lm')
    line(63,156,1217,156)
    def dot(x,y,c,r=7):D.ellipse((x-r,y-r,x+r,y+r),fill=c)
    def card():
        a,b,c=screen[i][1:]
        txt(640,238,a,32,mist);txt(640,353,b,43,gold);txt(640,475,c,28,mint,'b')
    def side():
        a,b,c=screen[i][1:]
        txt(910,254,a,29,mist);txt(910,358,b,35,gold);txt(910,467,c,25,mint,'b')
    if i in [0,1,2,3,4,5,6,7,8,9,10]:
        for k in range(1,6):
            y=183+k*61
            txt(90,y,'k='+str(k),21,mist)
            count=2**(k*k-k)
            f=2**(1-k)
            for j in range(min(count,512)+1):
                xx=147+426*f*j/min(count,512)
                dot(xx,y,mint,3 if k>2 else 5)
        if i<8:
            m=1+int(5*v)
            for j in range(2**m+1):line(147+426*j/2**m,202,147+426*j/2**m,521,rail,1)
        txt(333,551,'Schematic   /   dense rows sampled',21,gold)
        side()
    elif i in (11,12,13):
        for j in range(22):
            a=math.pi*j/22
            x=338+42*math.sin(5*a);y=365+48*math.cos(3*a)
            u=144*math.cos(a);w=144*math.sin(a)
            line(x-u,y-w,x+u,y+w,mint if j<22*v else rail,3)
        side()
    else:card()
    line(63,595,1217,595);line(63,595,63+1154*t/112,595,mint,3)
    lines=['']
    for word in rows[i].split():
        if face('r',28).getlength(lines[-1]+' '+word)>1146: lines.append('')
        lines[-1]=(lines[-1]+' '+word).strip()
    assert len(lines)<=2,lines
    for j,z in enumerate(lines):txt(640,654-(len(lines)-1)*18+j*37,z,28,ice,'r')
    return im
def stamp(n):return '00:%02d:%02d.000'%(n//60,n%60)
Path('Film.en.vtt').write_text('WEBVTT\n\n'+''.join(stamp(7*i)+' --> '+stamp(7*i+7)+'\n'+s+'\n\n' for i,s in enumerate(rows)))
for i in range(17):frame(i*7+4)
args=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','12','-i','-']
if len(sys.argv)>1:
    for f in Path(sys.argv[1]).read_text().splitlines():args+=['-i',f]
    args+=['-filter_complex','[1:a][2:a]concat=n=2:v=0:a=1,apad=whole_dur=119[a]','-map','0:v','-map','[a]','-c:a','aac','-b:a','96k','-ac','1']
p=sp.Popen(args+['-threads','4','-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-movflags','+faststart','-t','119','Film.mp4'],stdin=sp.PIPE)
for i in range(119*12):p.stdin.write(frame(i/12).tobytes())
p.stdin.close()
if p.wait():raise SystemExit(1)
