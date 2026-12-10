import glob,random,numpy as np,os,shutil,warnings
warnings.filterwarnings("ignore")
from transformers.utils import logging; logging.set_verbosity_error(); logging.disable_progress_bar()
from transformers import pipeline
from PIL import Image
ex=pipeline("image-feature-extraction", model="/tmp/folhas/modelo", device=-1, pool=True)
EXCL=set(open("/tmp/tl/excl.txt").read().split("\n"))
src={"ferrugem":"Corn rust leaf","queima":"Corn leaf blight"}
def feat(f):
    v=np.array(ex(Image.open(f).convert("RGB"))[0]); return v/np.linalg.norm(v)
test={c:sorted(glob.glob(f"/tmp/folhas/pd/test/{d}/*")) for c,d in src.items()}
tf=[feat(f) for c in test for f in test[c]]
tf=np.array(tf)
out="/tmp/tl/milho_campo"; shutil.rmtree(out,ignore_errors=True)
random.seed(1)
for c,d in src.items():
    fs=sorted(glob.glob(f"/tmp/pdfull/train/{d}/*")); random.shuffle(fs)
    kept=[];kf=[]
    for f in fs:
        try:
            im=Image.open(f).convert("RGB")
        except Exception: continue
        if min(im.size)<150 or f in EXCL: continue
        v=feat(f)
        if (tf@v).max()>0.97: print("dup test",f); continue
        if kf and (np.array(kf)@v).max()>0.95: print("dup train",f); continue
        kept.append((f,im)); kf.append(v)
        if len(kept)==30: break
    os.makedirs(f"{out}/treino/{c}",exist_ok=True); os.makedirs(f"{out}/teste/{c}",exist_ok=True)
    for i,(f,im) in enumerate(kept):
        im.thumbnail((400,400)); im.save(f"{out}/treino/{c}/{c}_{i+1:02d}.jpg",quality=85)
        open(f"{out}/origem.txt","a").write(f"treino/{c}/{c}_{i+1:02d}.jpg\tPlantDoc-Dataset/train/{d}/{os.path.basename(f)}\n")
    for i,f in enumerate(test[c]):
        im=Image.open(f).convert("RGB"); im.thumbnail((400,400)); im.save(f"{out}/teste/{c}/{c}_t{i+1:02d}.jpg",quality=85)
        open(f"{out}/origem.txt","a").write(f"teste/{c}/{c}_t{i+1:02d}.jpg\tPlantDoc-Dataset/test/{d}/{os.path.basename(f)}\n")
