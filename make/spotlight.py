# Writes the Spotlight page into site/index.html. Change words or times here, then run it again in the folder that holds make and site: python make/spotlight.py
# Times are in screens of scroll of the story: fades in from, to, fades out from, to. They belong to the tables in js/spot.js. The walk from work to work is not counted here,
# js/week.js puts it in after the third screen, as long as there are works. The words of the works come from data/spotlight.json
import re
p='site/index.html';s=open(p).read()
wk=open('site/js/week.js').read();BASE,EACH=(float(re.search(k+r'=([\d.]+)',wk).group(1)) for k in('BASE','EACH'));N=BASE+EACH # without works you stop once, at the open place
w=lambda *q:','.join('%g'%x for x in q)
def h(a,b=None,tag='h2'):return f'<{tag} class="h"><span class="ln" style="--i:0"><i>{a}</i></span>'+(f' <span class="ln fill" style="--i:1"><i>{b}</i></span>' if b else '')+f'</{tag}>'
def shot(n,alt):return f'<picture class="shot"><source media="(min-width:800px) and (orientation:landscape)" srcset="img/spot-{n}-w.webp"><img src="img/spot-{n}.webp" alt="{alt}" loading="lazy"></picture>'
def t(q,inner,extra='',cap=False):return f'<div class="t low{" cap" if cap else ""}" data-w="{w(*q)}"{extra}>{inner}</div>'
from urllib.parse import quote
MAIL='mailto:magistics.contact@gmail.com?subject=Spotlight&amp;body='+quote('Title:\nYour name:\nYour domain:\nLink to the work:\nPicture: (add it to this mail)\n\nYes, you can show it with my name on your site and your socials.')
WA='https://chat.whatsapp.com/IEFPkoRtlfPBtX2FGXZCHs'
X=f'<main id="m-spotlight" data-at="spotlight" data-title="Spotlight, Magistics" hidden>\n<section class="film" id="spot" style="--n:{N:g}"><div class="pin"><picture><source media="(min-width:800px) and (orientation:landscape)" srcset="img/spot-w.webp"><img class="still" src="img/spot.webp" alt="Ten black stones stand in a ring at night. In their middle a thousand people hold up lights, and the lights write the word Spotlight in the air" loading="lazy"></picture>'
X+=t((-.02,-.01,1.0,1.35),'<h1 class="vh">Spotlight</h1><p class="p">Every week, up to ten works from our community hang here, one on each stone. Want yours here? Tap “Send work”.</p><p class="hint" aria-hidden="true">Scroll</p>',' data-first',True)
X+=shot('open','One of the stones up close. A frame of small lights on it says: your work')+t((0,0,0,0),h('Your work','hangs here.')+'<p class="p">One stone for each work, for a week, with its title, your name, your domain and a link.</p>',' data-stop')
X+=t((3.5,3.7,4.25,4.45),h('This is how','it gets there.')+'<p class="p" hidden></p>',' data-how')
X+=shot('chair','A thousand lights draw a chair in the air above the crowd')
for q,a,b in((4.7,'Make','a chair.'),(6.05,'Write','a song.'),(7.4,'Build','a robot.'),(8.75,'Sew','a dress.'),(10.1,'Tell','a story.')):X+=t((q,q+.2,q+.6,q+.8),h(a,b))
X+=t((11.1,11.3,11.75,11.95),h('If you made it,','it counts.')+'<p class="p">Any work, from any domain.</p>')
X+=shot('send','A paper plane made of a thousand lights flies over the crowd')+t((12.35,12.6,13.3,13.55),h('Send','it in.')+'<p class="p">Its title, your name, your domain, a picture and a link. A&nbsp;mail is enough.</p>')
X+=shot('vote','The ring seen from above. The lights of the crowd go out to ten stones like the spokes of a wheel')+t((14.2,14.5,15.3,15.55),h('The community','picks.')+'<p class="p">One poll a week. Up to ten works get a stone here, and a post on our socials.</p>')
X+=shot('yours','A red frame of light with a white plus in it. One person stands in front of it')+t((16.8,17.15,99,100),h('Now show us','yours.')+f'<p class="p">Send it now, or ask in the community first.</p><p class="acts"><a class="btn" href="{MAIL}">Send your work</a><a class="lnk" href="{WA}" target="_blank" rel="noopener">Join on WhatsApp</a></p>')
X+='</div></section>\n</main>\n'
s,n=re.subn(r'<main id="m-spotlight".*?</main>\n',lambda m:X,s,flags=re.S);assert n==1
open(p,'w').write(s);print(N,'screens without works');print(re.findall(r'data-w="([^"]*)"',X))
