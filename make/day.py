# The letters of the Events page: four words that the sun writes, two names in steel, and the hours of the dial. Outlines of Anek Latin, whole numbers (1000 = height of a capital).
# A new slab = one more name in STEEL. Run it in the folder that holds make and site.
import json,re
src=open('make/names.py').read();exec(src[:src.index('out={}')]) # the same outlines as the partner names
out={'light':{},'steel':{},'hour':{}}
for id,w in(('tech','TECH'),('design','DESIGN'),('culture','CULTURE'),('yours','YOURS')):out['light'][id]=word(w,122,.07,430)
for id,w in(('hackinverse','HACKINVERSE'),('workshops','WORKSHOPS')):out['steel'][id]=word(w,118,.045,400)
for n in range(1,13):out['hour'][str(n)]=word(str(n),112,.03,300)
for a in out:print(a,{k:(v['w'],sum(len(c)//2 for g in v['g'] for part in g for c in part)) for k,v in out[a].items()})
json.dump(out,open('site/data/day.json','w'),separators=(',',':'))
import os;print(os.path.getsize('site/data/day.json'),'bytes')
