import re
s=open("/home/claude/video/hib/voz.py").read(); s=s.replace('d=sys.argv[1]; Y=','d="/home/claude/largo_tig"; Y='); s=s.replace('p.get("vel",1.10)','p.get("vel",1.04)'); s=re.sub(r'GAP=([\d.]+)','GAP=.42',s); s=s.replace('p.get("cola",TAIL)','p.get("cola",.9)')
exec(s)
