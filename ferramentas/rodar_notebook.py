import nbformat,sys,time,re
from nbclient import NotebookClient
src,dst,cwd=sys.argv[1:4]
nb=nbformat.read(src,as_version=4); orig={}
for i,c in enumerate(nb.cells):
    if c.cell_type=='code' and re.search(r'^\s*!.*\b(pip|wget|unzip|ls)\b',c.source,re.M):
        orig[i]=c.source; c.source='pass'
cl=NotebookClient(nb,timeout=900,kernel_name='python3',allow_errors=True,resources={'metadata':{'path':cwd}})
t=time.time();cl.execute();print(src.split('/')[-1],'tempo',round(time.time()-t),'s')
for i,s in orig.items(): nb.cells[i].source=s; nb.cells[i].outputs=[]; nb.cells[i].execution_count=None
errs=[(i,o.ename,o.evalue[:150]) for i,c in enumerate(nb.cells) if c.cell_type=='code' for o in c.outputs if o.output_type=='error']
for e in errs: print("ERRO",e)
nbformat.write(nb,dst)
