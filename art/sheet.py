import sys,glob,os
from PIL import Image,ImageDraw
out,pat,cols,sz=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
fs=sorted(glob.glob(pat)); rows=-(-len(fs)//cols)
im=Image.new('RGB',(cols*sz,rows*sz),'#7a8fa8'); d=ImageDraw.Draw(im)
for i,f in enumerate(fs):
    a=Image.open(f).convert('RGBA'); a.thumbnail((sz,sz)); im.paste(a,(i%cols*sz,i//cols*sz),a); d.text((i%cols*sz+4,i//cols*sz+2),os.path.basename(f)[:-4],fill='white')
im.save(out)
