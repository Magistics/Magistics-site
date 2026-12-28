# Names of the parts of the Community stone, in steel. Outlines of Anek Latin, whole numbers (1000 = height of a capital). One more part of the stone = one more name in STEEL. Run it in the folder that holds make and site.
import json,re
src=open('make/names.py').read();exec(src[:src.index('out={}')]) # the same outlines as the partner names
STEEL=[('spotlight','SPOTLIGHT')]
out={'steel':{k:word(w,118,.05,400) for k,w in STEEL}}
print({k:v['w'] for k,v in out['steel'].items()});json.dump(out,open('site/data/lift.json','w'),separators=(',',':'))
