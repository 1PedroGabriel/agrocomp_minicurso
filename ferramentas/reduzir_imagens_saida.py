import nbformat,sys,base64,io
from PIL import Image
for p in sys.argv[1:]:
    nb=nbformat.read(p,4); n=0
    for c in nb.cells:
        for o in c.get('outputs',[]):
            d=o.get('data',{})
            if 'image/png' in d:
                im=Image.open(io.BytesIO(base64.b64decode(d['image/png']))).convert('RGB')
                if im.width>1600: im=im.resize((1600,int(im.height*1600/im.width)))
                b=io.BytesIO(); im.save(b,'JPEG',quality=82)
                del d['image/png']; d['image/jpeg']=base64.b64encode(b.getvalue()).decode(); n+=1
    nbformat.write(nb,p); print(p,n)
