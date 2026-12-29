# Writes the About page into site/index.html. Change words or times here, then run it again in the folder that holds make and site: python make/about.py
# Times are in screens of scroll, N screens in all: fades in from, to, fades out from, to. They belong to the tables in js/first.js
import re
N=26.5;p='site/index.html';s=open(p).read()
w=lambda a,b,c,d:','.join(('%.4f'%(x/N) if 0<x<N else '%g'%x).lstrip('0') if 0<x<N else '%g'%x for x in(a,b,c,d))
def h(a,b=None,tag='h2',big=''):return f'<{tag} class="h {big}"><span class="ln" style="--i:0"><i>{a}</i></span>'+(f' <span class="ln fill" style="--i:1"><i>{b}</i></span>' if b else '')+f'</{tag}>'
def shot(n,alt):return f'<picture class="shot"><source media="(min-width:560px) and (orientation:landscape)" srcset="img/first-{n}-w.webp"><img src="img/first-{n}.webp" alt="{alt}" loading="lazy"></picture>'
def t(tm,inner,cap=False,extra='',up=False):return f'<div class="t low{" cap" if cap else ""}{" up" if up else ""}" data-w="{w(*tm)}"{extra}>{inner}</div>'
def year(y):return f'<h2 class="vh">{y}</h2>'
WA='https://chat.whatsapp.com/IEFPkoRtlfPBtX2FGXZCHs'
X='<main id="m-about" data-at="about" data-title="About, Magistics" hidden>\n<section class="film" id="first" style="--n:26.5"><div class="pin"><picture><source media="(min-width:560px) and (orientation:landscape)" srcset="img/first-w.webp"><img class="still" src="img/first.webp" alt="A huge raw block of rock stands in still water at night, with 2026 in steel on it. In its front there is a smooth black door, and one person with a lamp stands next to it" loading="lazy"></picture>'
X+=t((-.02,-.01,.95,1.3),h('How it','started.','h1')+'<p class="p">Magistics was never planned as a brand. <span class="mv">Scroll back, layer by layer.</span></p><p class="hint" aria-hidden="true">Scroll</p>')
X+=shot('2026','The raw block with 2026 on it. A crowd with lamps stands in front of it')+t((1.9,2.2,3.2,3.55),year(2026)+'<p class="p">Magistics ran its own events. HackInverse 0.5 was online, and 1.0 was its first full day in person.</p><p class="next mv">Touch the stone. The light follows you.</p>',1,up=True)
X+=shot('2025','The raw layer slid away. A smooth black block with 2025 on it is left, about half as tall, with fewer people in front of it')+t((6.45,6.75,7.45,7.75),year(2025)+'<p class="p">The team entered its first hackathon as Magistics, then helped run an event for others. By the end of the year it was a community.</p>',1,up=True)
X+=shot('2024','The next block, half as tall again, with 2024 on it. Six people with lamps stand in front of it')+t((9.95,10.25,11.15,11.45),year(2024)+'<p class="p">Abhirup had just found out what a hackathon is. He founded the original Magistics hackathon team, gathered five people and led them. They couldn’t even sign up for the first one.</p>',1)
X+=shot('2023','A block with 2023 on it, not much taller than a room. One person stands in front of it, alone')+t((13.15,13.4,14.25,14.55),year(2023)+'<p class="p">Just Abhirup. He wanted to change, so he signed up for his first programming contests. Nobody else from his college batch was doing that yet.</p>',1)
X+=shot('stone','The first stone, polished and as tall as a door, in the shape of the small piece of the logo. One person with a lamp stands in front of it')+t((15.95,16.25,16.95,17.25),h('Something','of his own.')+'<p class="p">That’s what he had wanted to build since he was a child.</p>')
X+=shot('abhirup','Abhirup, the founder of Magistics, in the light of his lamp')+t((18.25,18.6,19.6,19.85),h('Meet','Abhirup.')+'<p class="p">Abhirup Datta Khan is a UI/UX designer. He started Magistics to be a brand where everyone can belong, whether you come from tech, design, culture or any other domain.</p><p class="acts"><a class="lnk" href="https://www.abhirupdatta.in/" target="_blank" rel="noopener">See his own site</a></p>')
X+=t((20.5,20.66,20.98,21.14),h('One person.'))+t((21.28,21.44,21.72,21.88),h('A team of six.'))+t((22.0,22.16,22.46,22.62),h('A community.'))
X+=t((22.86,23.06,23.75,23.95),h('A brand everyone','can belong to.',big='big'),up=True)
X+=t((24.1,24.35,24.9,25.1),'<p class="p">A whole team runs it with me now. Their names and faces come here next.</p>',1,up=True)
X+=shot('2027','All layers are back on the block, and people with lamps stand in front of it. Around it red lines of light draw the next layer, with 2027 on it')+t((25.75,26.0,1.2*N,1.3*N),h('The next layer','is still open.')+f'<p class="p">HackInverse 1.0 was just the beginning. Workshops start in February 2027, for every domain.</p><p class="acts"><a class="btn" href="{WA}" target="_blank" rel="noopener">Join on WhatsApp</a><a class="lnk" href="#events" data-page="events">See our events</a><a class="lnk" href="mailto:magistics.contact@gmail.com">Write to us</a></p>')
X+='</div></section>\n</main>\n'
X=X.replace(f'data-w="{w(25.75,26.0,1.2*N,1.3*N)}"','data-w="%s,%s,1.2,1.3"'%tuple(w(25.75,26.0,1,1).split(',')[:2]))
if 'id="crew"' in s:raise SystemExit('Stopped: the team and its order stand only in index.html now, this would delete them. Change the words of About in index.html.')
if '<main id="m-about"' in s:s=re.sub(r'<main id="m-about".*?</main>\n',lambda m:X,s,flags=re.S)
else:s=s.replace('<footer class="sheet">',X+'<footer class="sheet">',1)
open(p,'w').write(s);print(re.findall(r'data-w="([^"]*)"',X))
