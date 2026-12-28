# The years of the About page, in steel. Outlines of Anek Latin, whole numbers (1000 = height of a capital). One more year = one more entry in YEARS. Run it in the folder that holds make and site.
import json,os
src=open('make/names.py').read();exec(src[:src.index('out={}')]) # the same outlines as the partner names
YEARS=['2027','2026','2025','2024','2023']
out={'years':{y:word(y,112,.045,380) for y in YEARS}}
print({k:(v['w'],sum(len(c)//2 for g in v['g'] for part in g for c in part)) for k,v in out['years'].items()});json.dump(out,open('site/data/first.json','w'),separators=(',',':'));print(os.path.getsize('site/data/first.json'),'bytes')
