# The tab icon and the home screen icons, drawn from the four pieces of the logo. python3 make/icons.py [folder]
# Needs: pip install cairocffi pillow shapely
import io,os,sys
import cairocffi as cairo
from PIL import Image,ImageFilter,ImageChops
from shapely.geometry import Polygon
from shapely.ops import unary_union
OUT=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(__file__),'..','site')
P=[[(635,302),(635,465),(509,573),(509,505),(323,668),(215,668)],[(666,302),(823,302),(666,438)],[(851,317),(851,668),(733,668),(733,516),(666,573),(666,477)],[(635,505),(635,668),(449,668)]]
X0,X1,Y0,Y1=215,851,302,668;BLACK=(5,5,6);WHITE=(244,244,242);RED=(224,32,42)
def place(size,share): # the logo takes this share of the width
    k=size*share/(X1-X0);return k,(size-(X1-X0)*k)/2-X0*k,(size-(Y1-Y0)*k)/2-Y0*k
def draw(shapes,size,share): # any of the shapes below, as a mask
    s=cairo.ImageSurface(cairo.FORMAT_A8,size,size);c=cairo.Context(s);c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD);k,x,y=place(size,share)
    for q in shapes:
        for ring in[q.exterior,*q.interiors]:
            for i,(u,v) in enumerate(list(ring.coords)[:-1]):(c.line_to if i else c.move_to)(u*k+x,v*k+y)
            c.close_path()
        c.fill()
    s.flush();return Image.frombuffer('L',(s.get_stride(),size),bytes(s.get_data()),'raw','L',0,1).crop((0,0,size,size))
def pieces(gap=0):return[Polygon(p).buffer(-gap,join_style=2) if gap else Polygon(p) for p in P] # gap: every piece a little smaller, so the gaps stay open when the icon is tiny
def gaps(): # the space between the four pieces
    a=unary_union([Polygon(p) for p in P]);g=a.buffer(24,join_style=2).buffer(-24,join_style=2).difference(a);return[q for q in getattr(g,'geoms',[g]) if q.area>200]
def tile(size,share,gap=0,glow=False):
    im=Image.new('RGB',(size,size),BLACK)
    if glow: # on the home screen, where there is room for it: a red light stands behind the logo, where the gaps meet, and shines through them, like on Home
        k,x,y=place(size,share);cx,cy=655*k+x,487*k+y;R=250*k;g=draw(gaps(),size,share);s=cairo.ImageSurface(cairo.FORMAT_A8,size,size);c=cairo.Context(s);r=cairo.RadialGradient(cx,cy,0,cx,cy,R)
        for t,v in((0,1),(.35,.86),(.7,.34),(1,0)):r.add_color_stop_rgba(t,0,0,0,v)
        c.set_source(r);c.paint();s.flush();f=Image.frombuffer('L',(s.get_stride(),size),bytes(s.get_data()),'raw','L',0,1).crop((0,0,size,size));g=ImageChops.multiply(g.filter(ImageFilter.GaussianBlur(size*.0022)),f);soft=lambda r,v:g.filter(ImageFilter.GaussianBlur(size*r)).point(lambda x:min(255,int(x*v)))
        for m,c in((soft(.060,1.0),(110,8,14)),(g,(232,30,40))):im=ImageChops.add(im,Image.composite(Image.new('RGB',(size,size),c),Image.new('RGB',(size,size)),m))
    im.paste(WHITE,(0,0,size,size),draw(pieces(gap),size,share));return im
if __name__=='__main__':
    os.makedirs(os.path.join(OUT,'icons'),exist_ok=True);o=lambda n:os.path.join(OUT,n)
    small={16:tile(16,.90,6),32:tile(32,.86,4),48:tile(48,.82,2)}
    small[48].save(o('favicon.ico'),sizes=[(16,16),(32,32),(48,48)],append_images=[small[16],small[32]])
    k,x,y=place(64,.84);d=''.join('M'+'L'.join('%g %g'%(round(u*k+x,2),round(v*k+y,2)) for u,v in list(Polygon(p).buffer(-3,join_style=2).exterior.coords)[:-1])+'Z' for p in P)
    open(o('icons/icon.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><path fill="#050506" d="M0 0h64v64H0z"/><path fill="#f4f4f2" d="%s"/></svg>\n'%d)
    tile(180,.78,0,True).save(o('icons/apple-touch-icon.png'));tile(192,.80,0,True).save(o('icons/icon-192.png'));tile(512,.80,0,True).save(o('icons/icon-512.png'));tile(512,.66,0,True).save(o('icons/icon-mask.png')) # .66: the corners of the logo stay inside the circle Android may cut
    for n in('favicon.ico','icons/icon.svg','icons/apple-touch-icon.png','icons/icon-192.png','icons/icon-512.png','icons/icon-mask.png'):print(n,os.path.getsize(o(n)),'bytes')
