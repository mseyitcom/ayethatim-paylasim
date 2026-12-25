import subprocess,sys
from PIL import Image
ts=[float(x) for x in sys.argv[2:]]
subprocess.run(["python3","frames.py","still"]+[str(t) for t in ts],check=True)
c=3;s=Image.new('RGB',(c*640,-(-len(ts)//c)*360))
for i,t in enumerate(ts): s.paste(Image.open(f'still_{t}.jpg').resize((640,360),Image.LANCZOS),(i%c*640,i//c*360))
s.save(sys.argv[1],quality=90)
