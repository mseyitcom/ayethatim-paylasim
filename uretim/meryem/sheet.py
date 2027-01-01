import sys
from PIL import Image
ts=sys.argv[2:];W,H=360,640;c=min(6,len(ts));r=-(-len(ts)//c)
im=Image.new("RGB",(W*c,H*r))
for i,t in enumerate(ts): im.paste(Image.open(f"still_{float(t)}.jpg").resize((W,H)),(i%c*W,i//c*H))
im.save(sys.argv[1],quality=90)
