import subprocess,sys
from PIL import Image
ts=[float(x) for x in sys.argv[2:]];subprocess.run(["python3","frames.py","still"]+[str(t) for t in ts],check=True)
c=6;s=Image.new('RGB',(c*360,-(-len(ts)//c)*640))
for i,t in enumerate(ts): s.paste(Image.open(f'still_{t}.jpg').resize((360,640),Image.LANCZOS),(i%c*360,i//c*640))
s.save(sys.argv[1],quality=90)
