"""folha.py saida.jpg largura tempo... : cola os stills lado a lado, com o tempo escrito. SAIDA= escolhe a pasta."""
import sys,os; from PIL import Image,ImageDraw,ImageFont
o,w=sys.argv[1],int(sys.argv[2]); ts=sys.argv[3:]; f=[f'{os.environ.get("SAIDA","saida")}/q{float(t):06.3f}.png' for t in ts]; h=w*16//9; c=min(len(f),max(1,2100//w)); l=-(-len(f)//c)
s=Image.new('RGB',(w*c,h*l)); F=ImageFont.load_default(18)
for i,n in enumerate(f): s.paste(Image.open(n).convert('RGB').resize((w,h),Image.LANCZOS),(i%c*w,i//c*h)); ImageDraw.Draw(s).text((i%c*w+6,i//c*h+4),ts[i],font=F,fill='#f33',stroke_width=2,stroke_fill='#000')
s.save(o,quality=92)
