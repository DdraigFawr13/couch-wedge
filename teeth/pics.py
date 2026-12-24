import subprocess,os,tempfile,numpy as np
from PIL import Image
SC=os.environ['LOCALAPPDATA']+r'\ArtCraft Launcher\apps\solidcraft\solidcraft-cli.exe'; ED=r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
here=os.path.abspath('../infographic'); url='file:///'+here.replace('\\','/')+'/couch-wedge-story.html'; tmp=tempfile.mkdtemp()
S=lambda v,o,w,h: subprocess.Popen([SC,'snapshot','couch-wedge-v8.sc','--out',o,'--view',v,'--no-axes','--no-grid','--width',str(w),'--height',str(h)],stdout=subprocess.DEVNULL)
B=lambda n,w,h,k: subprocess.Popen([ED,'--headless=new','--disable-gpu','--hide-scrollbars','--user-data-dir='+os.path.join(tmp,n),f'--force-device-scale-factor={k}',f'--window-size={w},{h}','--virtual-time-budget=4000','--screenshot='+os.path.join(tmp,n+'.png'),url],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
for p in [S('top','a.png',1200,900),S('iso','b.png',1800,1350),B('wide',760,12500,2),B('phone',500,15500,1)]: p.wait()
a=Image.open('a.png').convert('RGB').crop((200,150,1000,750)); b=Image.open('b.png').convert('RGB').crop((330,230,1430,1190)).resize((688,600)); W=Image.new('RGB',(1488,600)); W.paste(a,(0,0)); W.paste(b,(800,0)); W.save('../final/couch-wedge-v8.png')
def look(n,out,cols,sc):
    im=Image.open(os.path.join(tmp,n+'.png')).convert('RGB'); d=(np.abs(np.array(im).astype(int)-np.array([36,56,168])).max(2)>6).any(1); im=im.crop((0,0,im.width,np.nonzero(d)[0].max()+1)); print(n,im.size)
    if n=='wide': im.save(here+'/couch-wedge-story.png')
    s=im.height//cols+1; w=int(im.width*sc); W=Image.new('RGB',(w*cols,int(s*sc)),'white')
    for i in range(cols): c=im.crop((0,i*s,im.width,min(im.height,(i+1)*s))); W.paste(c.resize((w,int(c.height*sc))),(i*w,0))
    W.save(out)
look('wide','look1.png',4,.5); look('phone','look2.png',6,.8)

# three-column poster, cut only where the background colour changes at the left edge (section borders)
im=Image.open(here+'/couch-wedge-story.png'); a=np.array(im)[:,3].astype(int); H=im.height
cut=[y for y in range(700,H-60) if np.abs(a[y]-a[y-1]).max()>25 and np.abs(a[y+40]-a[y]).max()<6 and (np.abs(a[y:y+40]-a[y]).max()<6)]
cut=[c for c in cut if c>1000]; assert len(cut)==12,cut
B=[0]+cut+[H]; sec=[im.crop((0,B[k],im.width,B[k+1])) for k in range(13)]     # hero meet versions teeth rock arch drop edge missed lost honest print unknown
cols=[[0,1,2,11],[3,4,5],[6,7,8,9,10,12]]; hs=[sum(sec[k].height for k in c) for c in cols]; h=max(hs); gap=h-hs[1]
v=Image.open('../final/couch-wedge-v8.png').convert('RGB'); n=round(v.width*gap/v.height); v=v.resize((n,gap),Image.LANCZOS); bg=v.crop((0,0,4,gap)).resize((1520,gap)); bg.paste(v.crop((n-4,0,n,gap)).resize((760,gap)),(760,0)); bg.paste(v,((1520-n)//2,0)); v=bg
W=Image.new('RGB',(im.width*3+80,h),(26,29,61)); print('poster',W.size,hs)
for i,c in enumerate(cols):
    y=0
    for k in c: W.paste(sec[k],(i*(im.width+40),y)); y+=sec[k].height
    W.paste(v if i==1 else sec[c[-1]].getpixel((3,sec[c[-1]].height-3)),(i*(im.width+40),y,i*(im.width+40)+im.width,h))
W.save(here+'/couch-wedge-poster.png',optimize=True); W.resize((W.width//2,W.height//2)).save('look3.png'); Image.open(os.path.join(tmp,'phone.png')).crop((0,6200,500,7000)).save('look4.png')
