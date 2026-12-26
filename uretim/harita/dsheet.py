import subprocess,sys
from PIL import Image
ts=[float(x) for x in sys.argv[2:]];subprocess.run(["python3","dframes.py","still"]+[str(t) for t in ts],check=True)
c=6;s=Image.new('RGB',(c*340,-(-len(ts)//c)*604))
for i,t in enumerate(ts): s.paste(Image.open(f'dstill_{t}.jpg').resize((340,604),Image.LANCZOS),(i%c*340,i//c*604))
s.save(sys.argv[1],quality=90)
