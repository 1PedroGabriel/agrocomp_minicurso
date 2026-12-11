import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch
from PIL import Image
plt.rcParams.update({"font.size":12,"font.family":"DejaVu Sans"})
D="/tmp/fresh/dados"; O="/tmp/v5/fig/"
VERDE="#2e7d32"; CINZA="#555"; AZUL="#1565c0"; LARANJA="#e65100"

def caixa(ax,x,y,w,h,txt,cor,fs=12,alpha=1,txtcor="white"):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.02,rounding_size=0.06",fc=cor,ec="none",alpha=alpha))
    ax.text(x+w/2,y+h/2,txt,ha="center",va="center",color=txtcor,fontsize=fs,wrap=True)
def seta(ax,x0,y0,x1,y1,cor=CINZA):
    ax.add_patch(FancyArrowPatch((x0,y0),(x1,y1),arrowstyle="-|>",mutation_scale=18,color=cor,lw=1.8))

# 1. escada (duas versões)
def escada(parte):
    passos=[("Limiar\nfixo","nós escrevemos\na regra",1),
            ("K-means","agrupa sozinha,\nsem exemplos",2),
            ("Random\nForest","aprende com os\nnossos exemplos",2),
            ("Rede neural\n(MobileNetV2)","aprende com milhares;\nnós ensinamos a\núltima camada",2),
            ("YOLO","aprende onde\nestá cada objeto",2)]
    fig,ax=plt.subplots(figsize=(12,3.3)); ax.set_xlim(0,12.4); ax.set_ylim(0,3.3); ax.axis("off")
    for i,(t,s,p) in enumerate(passos):
        x=0.2+i*2.45; y=0.25+i*0.45
        ativo = p==parte
        caixa(ax,x,y,2.1,1.0,t,VERDE if ativo else "#c8c8c8",fs=12,txtcor="white" if ativo else "#444")
        ax.text(x+1.05,y-0.08,s,ha="center",va="top",fontsize=9.5,color="#222" if ativo else "#888")
        if i<4: seta(ax,x+2.12,y+0.6,x+2.43,y+0.95)
    ax.text(0.2,3.15,f"Parte {parte}: " + ("a regra ainda é nossa" if parte==1 else "a máquina aprende com exemplos"),fontsize=13,weight="bold",va="top")
    ax.text(12.3,0.1,"menos regra escrita à mão →",ha="right",fontsize=9.5,color="#888")
    fig.savefig(O+f"escada_parte{parte}.png",dpi=80,bbox_inches="tight"); plt.close(fig)
escada(1); escada(2)

# 2. pixel: foto -> zoom -> números
img=np.array(Image.open("/tmp/fresh1/dados/DSC00260.JPG").convert("RGB"))
r0,c0=700,300; n=6
fig,ax=plt.subplots(1,3,figsize=(13,4.3),gridspec_kw={"width_ratios":[1.4,1,1.25]})
ax[0].imshow(img); ax[0].add_patch(Rectangle((c0-40,r0-40),80+n,80+n,fill=False,ec="red",lw=2.5)); ax[0].set_title("foto: 1200 × 1600 pixels"); ax[0].axis("off")
p=img[r0:r0+n,c0:c0+n]
ax[1].imshow(p,interpolation="nearest"); ax[1].set_title(f"{n} × {n} pixels ampliados")
ax[1].set_xticks(range(n)); ax[1].set_yticks(range(n)); ax[1].tick_params(labelsize=9)
ax[1].set_xlabel("coluna"); ax[1].set_ylabel("linha")
ax[2].axis("off"); ax[2].set_title("cada pixel = (R, G, B), de 0 a 255")
for i in range(n):
    for j in range(n):
        R,G,B=p[i,j]; ax[2].text(j/n+0.5/n,1-(i/n+0.5/n),f"{R}\n{G}\n{B}",ha="center",va="center",fontsize=7.5,family="monospace",
            bbox=dict(fc=tuple(p[i,j]/255),ec="white",alpha=0.35,boxstyle="square,pad=0.25"))
fig.savefig(O+"pixel.png",dpi=72,bbox_inches="tight"); plt.close(fig)

# 3. K-means no espaço (r, g)
from sklearn.cluster import KMeans
f=img.astype(np.float32); s=f.sum(2,keepdims=True)+1e-6; px=(f/s).reshape(-1,3)
rng=np.random.default_rng(0); amostra=px[rng.choice(len(px),3000,replace=False)]
km=KMeans(3,n_init=4,random_state=0).fit(px[rng.choice(len(px),20000,replace=False)])
lab=km.predict(amostra); ordem=np.argsort(2*km.cluster_centers_[:,1]-km.cluster_centers_[:,0]-km.cluster_centers_[:,2])
nomes={ordem[0]:"solo e trilha",ordem[1]:"capim ralo",ordem[2]:"capim mais verde"}; cores={ordem[0]:"#8d6e63",ordem[1]:"#c0ca33",ordem[2]:VERDE}
fig,ax=plt.subplots(figsize=(6.5,4.6))
for k in range(3):
    m=lab==k; ax.scatter(amostra[m,0],amostra[m,1],s=6,alpha=.45,color=cores[k],label=nomes[k])
    ax.scatter(*km.cluster_centers_[k,:2],s=260,marker="X",color="black",edgecolor="white",lw=1.5)
ax.set_xlabel("r = R / (R+G+B)"); ax.set_ylabel("g = G / (R+G+B)"); ax.legend(loc="upper right",markerscale=3,fontsize=10)
ax.set_title("cada ponto é um pixel; X = centro do grupo")
fig.savefig(O+"kmeans.png",dpi=72,bbox_inches="tight"); plt.close(fig)

# 4. Random Forest por pixel
fig, ax = plt.subplots(figsize=(11, 4))
ax.set_xlim(0, 11)
ax.set_ylim(0, 4)
ax.axis("off")
caixa(ax, 0.1, 0.8, 2.1, 2.4, "R = 92\nG = 131\nB = 70\nExG = 0,34\ntextura = 0,03", AZUL)
ax.text(1.15, 3.5, "Um pixel", ha="center", weight="bold")
ax.text(5.5, 3.5, "Probabilidades por classe", ha="center", weight="bold")
ax.text(9.45, 3.5, "Resultado", ha="center", weight="bold")

# Exemplo com três árvores para mostrar a média de cada coluna.
probabilidades = np.array([[0.9, 0.1, 0], [0.7, 0.2, 0.1], [0.2, 0.6, 0.2]])
for x, classe in zip([5.0, 6.25, 7.5], ["Boa", "Fraca", "Solo"]):
    ax.text(x, 2.94, classe, ha="center", color=CINZA)
for i, linha in enumerate(probabilidades, start=1):
    y = 2.95 - 0.55 * i
    ax.text(3.65, y, f"Árvore {i}", ha="center", va="center")
    for x, valor in zip([5.0, 6.25, 7.5], linha):
        ax.text(x, y, f"{valor:.0%}", ha="center", va="center")
caixa(ax, 2.92, 0.35, 5.14, 0.6, "", "#e2efe3")
ax.text(3.65, 0.65, "Média", ha="center", va="center", weight="bold")
for x, media in zip([5.0, 6.25, 7.5], probabilidades.mean(axis=0)):
    ax.text(x, 0.65, f"{media:.0%}", ha="center", va="center", weight="bold")
seta(ax, 2.25, 2, 2.9, 2)
seta(ax, 8.1, 0.65, 8.6, 1.4)
caixa(ax, 8.55, 1.4, 1.8, 1.25, "Vegetação\nboa\n60%", VERDE)
fig.savefig(O + "floresta.png", dpi=130, bbox_inches="tight")
plt.close(fig)

# 5. CNN e transfer learning
fig,ax=plt.subplots(figsize=(13,5.4)); ax.set_xlim(0,13); ax.set_ylim(-0.3,5.4); ax.axis("off")
folha=np.array(Image.open(D+"/folhas/milho_ferrugem_1.jpg").convert("RGB").resize((160,160)))
for k,y in enumerate([3.25,0.35]):
    ax.imshow(folha,extent=(0.1,1.6,y,y+1.5))
    for j in range(5):
        h=1.5-0.22*j; ax.add_patch(Rectangle((2.0+j*0.55,y+(1.5-h)/2),0.38,h,fc="#90a4ae",ec="white"))
    ax.text(3.25,y-0.13,"camadas de convolução\n(aprenderam bordas, manchas, texturas)",ha="center",va="top",fontsize=9,color=CINZA)
    seta(ax,1.65,y+0.75,1.95,y+0.75); seta(ax,4.75,y+0.75,5.05,y+0.75)
    caixa(ax,5.1,y+0.2,1.7,1.1,"1280\nnúmeros",AZUL,fs=11)
    seta(ax,6.85,y+0.75,7.15,y+0.75)
caixa(ax,7.2,3.45,2.0,1.1,"última camada\n38 classes",CINZA,fs=10.5)
ax.text(9.4,4.0,"PlantVillage:\nfotos de laboratório",va="center",fontsize=10)
ax.text(0.1,5.3,"Antes: a rede inteira veio treinada",fontsize=12,weight="bold",va="top")
caixa(ax,7.2,0.55,2.0,1.1,"camada nova\n2 classes",LARANJA,fs=10.5)
ax.text(9.4,1.1,"treinada aqui com\n10 fotos de campo\npor doença (segundos, CPU)",va="center",fontsize=10)
ax.text(0.1,2.45,"Agora: guardamos tudo até os 1280 números e ensinamos só a última camada",fontsize=12,weight="bold",va="top",color=LARANJA)
for x in [2.0,5.1]:
    pass
ax.text(5.95,1.85,"congelado: não muda",fontsize=9,color=AZUL,ha="center",style="italic")
fig.savefig(O+"rede.png",dpi=72,bbox_inches="tight"); plt.close(fig)

# 6. YOLO: caixa, confiança e IoU
import csv
foto="20181001 (196).JPG"; im=np.array(Image.open(D+"/vacas/"+foto).convert("RGB"))
cx=[list(map(int,r[1:5])) for r in csv.reader(open(D+"/vacas/vacas_gabarito.csv")) if r[0]==foto]
from ultralytics import YOLO
rr=YOLO(D+"/modelos/gado_drone.pt").predict(D+"/vacas/"+foto,conf=0.35,imgsz=1280,device="cpu",verbose=False)[0]
k=int(rr.boxes.conf.argmax()); x0,y0,x1,y1=rr.boxes.xyxy[k].numpy().astype(int); cf=float(rr.boxes.conf[k]); m=60
crop=im[y0-m:y1+m,x0-m:x1+m]
fig,ax=plt.subplots(1,2,figsize=(11,4.4),gridspec_kw={"width_ratios":[1,1.15]})
ax[0].imshow(crop); ax[0].axis("off")
ax[0].add_patch(Rectangle((m,m),x1-x0,y1-y0,fill=False,ec="lime",lw=3))
ax[0].text(m,m-6,f"boi {cf:.2f}".replace(".",","),color="black",fontsize=11,bbox=dict(fc="lime",ec="none",pad=1.5))
ax[0].plot([m,m+x1-x0],[m,m+y1-y0],"o",color="yellow",ms=7)
ax[0].text(m-4,m+4,"(x0, y0)",color="yellow",ha="right",va="top",fontsize=10,weight="bold")
ax[0].text(m+x1-x0+4,m+y1-y0-2,"(x1, y1)",color="yellow",ha="left",va="bottom",fontsize=10,weight="bold")
ax[0].set_title("detecção = caixa + classe + confiança",fontsize=11)
a=ax[1]; a.set_xlim(0,10); a.set_ylim(0,7); a.axis("off"); a.set_aspect("equal")
a.add_patch(Rectangle((1,1.2),5,4,fc=VERDE,alpha=.25,ec=VERDE,lw=2.5)); a.text(1.1,5.35,"caixa à mão (A)",color=VERDE,fontsize=11)
a.add_patch(Rectangle((3.2,0.4),5,4,fc=AZUL,alpha=.25,ec=AZUL,lw=2.5)); a.text(8.2,0.05,"caixa do modelo (B)",color=AZUL,fontsize=11,ha="right")
a.add_patch(Rectangle((3.2,1.2),2.8,3.2,fc="none",ec="black",lw=2,hatch="//"))
a.set_title("acerto: as caixas se sobrepõem o bastante",fontsize=11)
fig.savefig(O+"yolo.png",dpi=72,bbox_inches="tight"); plt.close(fig)
print("ok")
