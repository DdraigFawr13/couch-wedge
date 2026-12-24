import subprocess,os,tempfile,numpy as np
from PIL import Image
SC=os.environ['LOCALAPPDATA']+r'\ArtCraft Launcher\apps\solidcraft\solidcraft-cli.exe'; ED=r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
here=os.path.abspath('../infographic'); url='file:///'+here.replace('\\','/')+'/couch-wedge-story.html'; tmp=tempfile.mkdtemp()
S=lambda v,o,w,h: subprocess.Popen([SC,'snapshot','couch-wedge-v8.sc','--out',o,'--view',v,'--no-axes','--no-grid','--width',str(w),'--height',str(h)],stdout=subprocess.DEVNULL)
B=lambda n,w,h,k: subprocess.Popen([ED,'--headless=new','--disable-gpu','--hide-scrollbars','--user-data-dir='+os.path.join(tmp,n),f'--force-device-scale-factor={k}',f'--window-size={w},{h}','--virtual-time-budget=4000','--screenshot='+os.path.join(tmp,n+'.png'),url],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
for p in [S('top','a.png',1200,900),S('iso','b.png',1800,1350),B('wide',760,8000,2),B('phone',500,10000,1)]: p.wait()
a=Image.open('a.png').convert('RGB').crop((200,150,1000,750)); b=Image.open('b.png').convert('RGB').crop((330,230,1430,1190)).resize((688,600)); W=Image.new('RGB',(1488,600)); W.paste(a,(0,0)); W.paste(b,(800,0)); W.save('../final/couch-wedge-v8.png')
def look(n,out,cols,sc):
    im=Image.open(os.path.join(tmp,n+'.png')).convert('RGB'); d=(np.abs(np.array(im).astype(int)-np.array([36,56,168])).max(2)>6).any(1); im=im.crop((0,0,im.width,np.nonzero(d)[0].max()+1)); print(n,im.size)
    if n=='wide': im.save(here+'/couch-wedge-story.png')
    s=im.height//cols+1; w=int(im.width*sc); W=Image.new('RGB',(w*cols,int(s*sc)),'white')
    for i in range(cols): c=im.crop((0,i*s,im.width,min(im.height,(i+1)*s))); W.paste(c.resize((w,int(c.height*sc))),(i*w,0))
    W.save(out)
look('wide','look1.png',3,.45); look('phone','look2.png',5,.8)
