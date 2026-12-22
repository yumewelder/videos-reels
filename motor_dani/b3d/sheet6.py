import sys
from PIL import Image
fs=sys.argv[2:]; W=330; H=587; n=len(fs); c=min(n,6); r=(n+c-1)//c
s=Image.new("RGB",(W*c,H*r))
for i,f in enumerate(fs): s.paste(Image.open(f).convert("RGB").resize((W,H)),((i%c)*W,(i//c)*H))
s.save(sys.argv[1],quality=88)
