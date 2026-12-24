"""Adds the detailed sections to infographic/index.html (kept as index_short.html) and writes the stand-alone page with embedded fonts."""
import base64,io,re,os,shutil
from PIL import Image
D='../infographic/'
if not os.path.exists(D+'index_short.html'): shutil.copy(D+'index.html',D+'index_short.html')
s=open(D+'index_short.html',encoding='utf8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
def png(f):
    b=io.BytesIO(); Image.open(f).quantize(64,method=Image.Quantize.FASTOCTREE).save(b,'PNG',optimize=True); return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
jpg=lambda f:'data:image/jpeg;base64,'+base64.b64encode(open(f,'rb').read()).decode()
def cut(a,b):   # take one section out and return it
    global s
    i=s.index(a); i=s.rindex('<section',0,i); j=s.index(b,i)+len(b); q=s[i:j]; s=s[:i]+s[j:]; return q

r('.drop b.n{','''.pair3{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}.pair3 figure{margin:0;display:grid;gap:10px;align-content:start}img{display:block;width:100%;height:auto}.two img{border-radius:6px}
.key{display:flex;align-items:center;gap:10px;font-size:15px;flex-wrap:wrap}.key i{display:block;width:150px;height:14px;border-radius:3px;background:linear-gradient(90deg,#fff3cd,#ffc629,#f07828,#be281e,#5a0a14)}
table{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums}th,td{text-align:left;padding:9px 10px 9px 0;border-top:1px solid currentColor;border-color:color-mix(in srgb,currentColor 25%,transparent);vertical-align:top}thead th{border:0;font:700 17px Gabarito,sans-serif}tbody th{font-weight:400}td{font-weight:700}
.legend{display:flex;gap:20px;flex-wrap:wrap;font-weight:700}.legend svg{width:16px;height:16px;display:inline-block;vertical-align:-2px;margin-right:7px}
.steps{list-style:none;margin:0;padding:0;counter-reset:s;display:grid;grid-template-columns:repeat(2,1fr);gap:22px 32px}.steps li{counter-increment:s;display:grid;grid-template-columns:44px 1fr;gap:0 12px}.steps li:before{content:counter(s);font:800 42px/1 Gabarito,sans-serif;color:var(--couch);grid-row:span 2}
.chart{max-width:760px}.chart text{font:600 13px Figtree,sans-serif;fill:currentColor}.chart .b{font-weight:800}.nar{display:none}#dropn text{paint-order:stroke;stroke:#fff;stroke-width:4px}
.drop b.n{''')
r('@media(max-width:600px){','@media(max-width:600px){.pair3,.steps{grid-template-columns:1fr}.pair3 img{max-width:320px}th,td{padding-right:7px;font-size:15px}.wid{display:none!important}.nar{display:block}')
fails=cut('Good-sounding ideas that lost','</section>'); honest=cut('How we kept ourselves honest','</section>'); drop=cut('What if someone drops the couch?','</section>'); unk=cut("What we don't know yet",'</section>')

anat='''<section class="band white"><div class="in">
<h2>Meet version 8</h2>
<p>One solid piece, printed lying on its side so it needs no supports. It weighs 167 g and takes about 3.2 hours.</p>
<svg id="anat" class="wid" viewBox="-78 -100 214 134" role="img" aria-label="Side view of version 8 with sizes: 6.1 inches long, 3.1 inches tall, 3.1 inches wide. It reaches 2.8 inches under the couch and sticks out 3.3 inches."></svg>
<svg id="anatn" class="nar" viewBox="-62 -96 176 126" role="img" aria-label="Side view of version 8 with numbered parts"></svg>
<table><thead><tr><th>Part</th><th>Size</th><th>What it does</th></tr></thead><tbody>
<tr><th>1. Steps</th><td>4 steps, ⅛ in each</td><th>Catch the couch's edge, whatever the exact gap</th></tr>
<tr><th>2. Low arch</th><td>¾ in tall</td><th>Keeps the middle off the carpet so there is nothing to pivot on</th></tr>
<tr><th>3. Two feet</th><td>6.1 in end to end</td><th>Share the couch's weight and stop it tipping</th></tr>
<tr><th>4. Five ribs</th><td>¼ in deep</td><th>Bite into the carpet, steep side facing the push</th></tr>
<tr><th>5. Even bevel</th><td>½ mm all round</td><th>Takes the sharpness off every edge</th></tr></tbody></table>
</div></section>

'''
i=s.index('<section class="band blue"><div class="in">\n<h2>It got lighter'); s=s[:i]+anat+s[i:]

r('<p class="note">Simulated, averaged over short, medium and plush carpet.','''<h3>The ribs win on every carpet type</h3>
<table><thead><tr><th>Pull resisted per 10 lb</th><th>Short</th><th>Medium</th><th>Plush</th></tr></thead><tbody>
<tr><th>Flat block</th><td>2.5 lb</td><td>2.5 lb</td><td>2.5 lb</td></tr><tr><th>Pointed teeth</th><td>8.5 lb</td><td>10.8 lb</td><td>14.2 lb</td></tr><tr><th>Full-width ribs</th><td>12.9 lb</td><td>21.1 lb</td><td>22.6 lb</td></tr></tbody></table>
<p class="note">Simulated. The bars average short, medium and plush carpet.''')

r('<h3>How far it tilts as the couch presses and shoves</h3>\n<div class="g" id="rock"></div>\n<p class="note">Simulated, on medium carpet over a foam pad. We had to guess how soft the pad is.</p>','''<h3>How far each version tilts, in degrees</h3>
<div class="legend" id="leg"></div>
<svg id="rockw" class="chart wid" viewBox="0 0 720 330" role="img" aria-label="Tilt of versions 1, 5 and 8 in seven conditions. Version 8 stays between 0.5 and 1.7 degrees. Version 1 tilts 2.2 to 7.5 degrees or tips. Version 5 tips in all but one."></svg>
<svg id="rockn" class="chart nar" viewBox="0 0 360 440" role="img" aria-label="Tilt of versions 1, 5 and 8 in seven conditions. Version 8 stays between 0.5 and 1.7 degrees."></svg>
<p class="note">Simulated. “Tips” means it leans until the couch stops it. We had to guess how soft the foam pad is.</p>''')

arch='''<section class="band pink"><div class="in">
<h2>Why not just fill in the middle?</h2>
<p>We tried it. These are the real stress maps from the strength test: the same 225 lb pressing down while the couch is pulled away. Darker plastic is working harder.</p>
<div class="key"><span>Relaxed</span><i></i><span>Near the safety limit (21 MPa)</span></div>
<div class="pair3">
<figure><img src="MAP1" alt="Stress map of the tall arch: dark areas at the front leg and under the first step"><figcaption><b>Tall arch (version 7).</b> The front leg is overworked.</figcaption></figure>
<figure><img src="MAP2" alt="Stress map of the low arch: smaller dark areas"><figcaption><b>Low arch (version 8).</b> A thicker leg spreads the load.</figcaption></figure>
<figure><img src="MAP3" alt="Stress map of the filled shape: mostly pale"><figcaption><b>Filled in.</b> The strongest, but it wobbles.</figcaption></figure></div>
<table><thead><tr><th></th><th>Tall arch</th><th>Low arch</th><th>Filled in</th></tr></thead><tbody>
<tr><th>Highest stress</th><td>20.1 MPa</td><td>15.7 MPa</td><td>13.3 MPa</td></tr>
<tr><th>Tilt on worn-in carpet</th><td>1.0°</td><td>1.0°</td><td>1.9°</td></tr>
<tr><th>Tilt on fresh carpet</th><td>1.1°</td><td>1.1°</td><td>4.2°</td></tr></tbody></table>
<p>The low arch keeps the steadiness and gets back most of the strength.</p>
</div></section>

'''.replace('MAP1',png('map_tall.png')).replace('MAP2',png('map_low.png')).replace('MAP3',png('map_filled.png'))
j=drop.index('<div class="three drop">')
drop=drop[:j]+'''<h3>Peak force on one wedge, in pounds</h3>
<svg id="dropw" class="chart wid" viewBox="0 0 720 200" role="img" aria-label="A drop of one eighth inch gives 210 to 260 pounds, three eighths of an inch 370 to 500, one inch 1,040 to 1,280. The safety limit is about 300 pounds and plastic usually breaks at 570 to 790."></svg>
<svg id="dropn" class="chart nar" viewBox="0 0 360 230" role="img" aria-label="A drop of one eighth inch gives 210 to 260 pounds, three eighths of an inch 370 to 500, one inch 1,040 to 1,280. The safety limit is about 300 pounds and plastic usually breaks at 570 to 790."></svg>
'''+drop[j:].replace('</div></div></section>','</div>\n<p class="note">Each bar runs from medium carpet to short carpet, both on a pad. They probably read high, because the couch frame’s own give is left out.</p></div></section>')
edge='''<section class="band blue"><div class="in">
<h2>Then a sharp eye caught the edges</h2>
<p>We had bevelled the body first and added the ribs afterwards. That left a little hook at every rib, and none of our tests noticed.</p>
<div class="two">
<figure><img src="E7" alt="Close-up of version 7: small hooks where each rib meets the bevel"><figcaption><b>Before:</b> hooks and notches where the ribs meet the body.</figcaption></figure>
<figure><img src="E8" alt="Close-up of version 8: one clean bevel around every rib"><figcaption><b>After:</b> body and ribs drawn as one shape, with one even bevel.</figcaption></figure></div>
</div></section>

'''.replace('E7',jpg('edge7.jpg'),1).replace('E8',jpg('edge8.jpg'),1)
miss='''<section class="band white"><div class="in">
<h2>What we missed, and what fixed it</h2>
<table><thead><tr><th>What we did</th><th>What it hid</th><th>What we do now</th></tr></thead><tbody>
<tr><th>Tested tipping on a hard floor</th><td>Rocking on carpet</td><th>Let it sink and tilt on soft carpet and a foam pad</th></tr>
<tr><th>Always pushed and pressed together</th><td>The push was levelling it out</td><th>Test each load alone too</th></tr>
<tr><th>Rewarded less plastic</th><td>The base shrank until it was unsteady</td><th>Check what every saving takes away</th></tr>
<tr><th>Tested steady weight only</th><td>What a drop does</td><th>Test sudden loads</th></tr>
<tr><th>Looked at whole-part pictures</th><td>Hooks at the ribs</td><th>Zoom in wherever two shapes meet</th></tr></tbody></table>
</div></section>

'''
use='''<section class="band white"><div class="in">
<h2>Print it and fit it</h2>
<ol class="steps">
<li><h3>Print one first</h3><p>On its side, no supports: 5 walls, 15% cubic infill, 0.2 mm layers, PLA+.</p></li>
<li><h3>Check the space</h3><p>It fits gaps of 2.3 to 2.75 in and reaches 2.8 in under the couch’s edge.</p></li>
<li><h3>Push it in, steps first</h3><p>Stop when a step catches the couch’s edge. The couch may rise by up to ⅛ in.</p></li>
<li><h3>Test it</h3><p>Sit down hard a few times and push the couch. If it rocks, note which way it tips.</p></li></ol>
<p class="note">It sticks out about 3.3 in behind the couch, so keep it where nobody will trip on it.</p>
</div></section>

'''
fails=fails.replace('band pink','band pink')
honest=honest.replace('</div></div></section>','</div>\n<p><b>One mark it missed:</b> we wanted version 8 to grip at least 90% as well as version 5 everywhere. It averaged 99%, but managed 88% in one of 12 cases: short carpet, 180 lb and no push.</p></div></section>')
k=s.index('</main>'); s=s[:k].rstrip()+'\n\n'+arch+drop+'\n\n'+edge+miss+fails+'\n\n'+honest+'\n\n'+use+unk+s[k:]
r(' It fits gaps of about 2.3 to 2.75 inches.','')

a=s.index("$('rock').innerHTML"); b=s.index('const load=x=>'); s=s[:a]+'''const mk=(t,x,y,q=6)=>t==0?`<circle cx="${x}" cy="${y}" r="${q}" fill="#fff"/>`:t==1?`<path d="M${x-q} ${y-q}h${2*q}v${2*q}h-${2*q}z" fill="#ff9c8b"/>`:`<path d="M${x} ${y-q-2}l${q+2} ${q+2}l-${q+2} ${q+2}l-${q+2} -${q+2}z" fill="#ffc629"/>`;
$('leg').innerHTML=['Version 1','Version 5','Version 8'].map((n,i)=>`<span><svg viewBox="0 0 16 16" aria-hidden="true">${mk(i,8,8,5.5)}</svg>${n}</span>`).join('');
const K=[['Medium carpet, no pad',2.2,4.3,.5],['Short carpet on a pad',5.2,99,.7],['Medium carpet on a pad',6,99,1],['Plush carpet on a soft pad',7.5,99,1.5],['Fresh carpet on a pad',7,99,1.1],['Worst gap size',99,99,1.5],['Couch pulled back',99,99,1.7]];
const rock=(x0,x1,xt,h,nar)=>{const X=v=>x0+(x1-x0)*v/8;let o=[0,2,4,6,8].map(v=>`<path d="M${X(v)} 22V${22+h*7}" stroke="#ffffff30"/><text x="${X(v)}" y="14" text-anchor="middle">${v}°</text>`).join('')+`<rect x="${xt-22}" y="22" width="44" height="${h*7}" rx="4" fill="#ffffff1c"/><text class="b" x="${xt}" y="14" text-anchor="middle">Tips</text>`;
K.forEach(([n,...v],i)=>{const y=22+h*i+(nar?h*.68:h/2),t=v.filter(q=>q>90).length;o+=`<text x="${nar?0:x0-16}" y="${nar?22+h*i+19:y+4.5}" ${nar?'':'text-anchor="end"'}>${n}</text>`+v.map((q,j)=>q>90?mk(j,xt+(t==2?(j?9:-9):0),y):mk(j,X(q),y)).join('')});return o};
$('rockw').innerHTML=rock(210,610,680,43);$('rockn').innerHTML=rock(8,268,326,58,1);
const drops=(x0,x1,h,nar)=>{const X=v=>x0+(x1-x0)*v/1300,H=30+h*3;let o=`<rect x="${X(570)}" y="30" width="${X(790)-X(570)}" height="${h*3}" fill="#ffd3cd"/><path d="${nar?[0,1,2].map(i=>`M${X(300)} ${30+h*i+24}V${30+h*(i+1)}`).join(''):`M${X(300)} 30V${H}`}" stroke="#1a1d3d" stroke-width="2" stroke-dasharray="5 4"/><text class="b" x="${X(300)}" y="20" text-anchor="middle">Safety limit</text><text class="b" x="${X(680)}" y="20" text-anchor="middle">Usually breaks</text>`;
[['⅛ in drop',210,260],['⅜ in drop',370,500],['1 in drop',1040,1280]].forEach(([n,a,b],i)=>{const y=30+h*i+(nar?h*.68:h/2);o+=`<text x="${nar?0:x0-14}" y="${nar?30+h*i+17:y+4.5}" ${nar?'':'text-anchor="end"'}>${n}: ${a.toLocaleString()}–${b.toLocaleString()} lb</text><rect x="${X(a)}" y="${y-8}" width="${X(b)-X(a)}" height="16" rx="4" fill="#d23a26"/>`});return o+[0,500,1000].map(v=>`<text x="${X(v)}" y="${H+18}" text-anchor="${v?'middle':'start'}">${v.toLocaleString()} lb</text>`).join('')};
$('dropw').innerHTML=drops(200,710,46);$('dropn').innerHTML=drops(0,355,56,1);
'''+s[b:]
# anatomy drawings
r("const base='<rect width","""const body=`<g transform="translate(-52 0)"><path d="${path(V[6][0],R8)}${feet(0)}" fill="#ffc629"/></g>`,num=(n,x,y,c='#1a1d3d')=>`<circle cx="${x}" cy="${y}" r="5.6" fill="${c}"/><text x="${x}" y="${y+2.7}" text-anchor="middle" style="font:800 7.6px Figtree,sans-serif;fill:#fff">${n}</text>`,
nums=num(1,20,-82)+`<path d="M20 -76V-68M25 -13" stroke="#1a1d3d"/>`+num(2,25,-9)+num(3,-40,-26)+`<path d="M-40 -20V-10" stroke="#1a1d3d"/>`+num(4,84,17)+`<path d="M84 11V5" stroke="#1a1d3d"/>`+num(5,76,-50)+`<path d="M71.5 -47L64 -43" stroke="#1a1d3d"/>`,
dim=(x1,y1,x2,y2)=>`<path d="M${x1} ${y1}L${x2} ${y2}${x1==x2?`M${x1-2.5} ${y1}h5M${x1-2.5} ${y2}h5`:`M${x1} ${y1-2.5}v5M${x2} ${y2-2.5}v5`}" fill="none" stroke="#5a5e85" stroke-width=".9"/>`,dt=(x,y,t,a='middle')=>`<text x="${x}" y="${y}" text-anchor="${a}" style="font:600 6.6px Figtree,sans-serif;fill:#3a3e66">${t}</text>`;
$('anat').innerHTML=`<path d="M-78 7H136" stroke="#2438a8" stroke-width="1"/><path d="M-78 -104H20V-67Q20 -64 17 -64H-78Z" fill="#d23a26" opacity=".16"/>`+body+nums+dt(-74,-70,'Couch','start')+dim(-52,27,104,27)+dt(26,25,'6.1 in long, 3.1 in wide')+dim(118,-73,118,7)+dt(121,-40,'3.1 in','start')+dt(121,-32,'tall','start')+dim(-52,-92,18,-92)+dt(-17,-95,'2.8 in under the couch')+dim(20,-92,104,-92)+dt(66,-95,'3.3 in sticks out');
$('anatn').innerHTML=`<path d="M-62 7H114" stroke="#2438a8" stroke-width="1"/>`+body+nums;
const base='<rect width""")
r("Shows how it grips, the versions","A detailed edition: sizes, how it grips, the versions")
open(D+'index.html','w',encoding='utf8').write(s)
o=open(D+'couch-wedge-story.html',encoding='utf8').read(); f=o[o.index("<style>\n@font-face"):o.index("</style>")+8]
t=re.sub(r'<link rel="stylesheet" href="https://fonts[^>]*>',lambda m:f,s); assert t!=s; open(D+'couch-wedge-story.html','w',encoding='utf8').write(t); print(len(s),len(t))
