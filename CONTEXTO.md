# Contexto do minicurso (para quem for editar este repositório, pessoa ou IA)

Atualizado em 10/12/2026. A estrutura está **congelada**: mude só o que o Pedro pedir.

## 1. O que é

- **Nome:** "Ensinando Máquinas a Enxergar o Campo: aplicações práticas de IA e Visão Computacional na agropecuária com Python".
- **Formato:** minicurso de **um dia** (nunca "aula"), presencial. Sábado 12/12/2026, das 8h às 17h, UEMA Campus Grajaú (MA), no VI Encontro Acadêmico ProfiTec ("Inovar para transformar"). Gratuito, com certificado.
- **Instrutor:** Pedro Gabriel Moreira Gonçalves, desenvolvedor e estudante de Engenharia de Computação. É a primeira vez que ministra; atua como facilitador.
- **Público:** curso de Agrocomputação, períodos variados. Sabem Python básico e não tiveram contato formal com IA nem com visão computacional.
- **Ideia central:** imagem → informação → decisão no campo. Todo problema fecha com uma decisão concreta. Ao longo do dia, a regra passa de nós para a máquina: limiar → K-means → Random Forest → rede neural → YOLO.
- **Ambiente:** Google Colab, em CPU. Não precisa de GPU, chave de API nem login (só a conta Google do próprio Colab). Há plano B offline.

## 2. Estrutura e horários (congelados)

| Horário | Bloco | Conteúdo | Decisão de campo |
| --- | --- | --- | --- |
| 08:00 | Abertura (10) | | |
| 08:10 | **Parte 1. A foto vira números** (60) | Python mínimo (laço, NumPy, pandas), foto como matriz (canais, uint8, recorte), regra do verde, ExG, limiar | retirar animais; manter, vedar e adubar, ou reformar o pasto |
| 09:10 | Pausa (15) | | |
| 09:25 | **2.1** (70) | K-means (sem rótulo) e Random Forest por pixel, treinada pela turma | mapa de manejo: manter, vedar e adubar, verificar |
| 10:35 | **2.2** (75) | MobileNetV2 pré-treinada (PlantVillage); a turma treina uma camada nova com fotos de campo (transfer learning) | chamar o técnico ou não |
| 11:50 | Folga (10) | | |
| 12:00 | Almoço | | |
| 13:30 | **2.3** (75) | YOLO conta gado em foto de drone; vídeo do curral com ByteTrack e linha de contagem | lotação; animal isolado; liberar o lote ou recontar |
| 14:45 | Pausa (15) | | |
| 15:00 | **2.4** (75) | Mini-projeto em duplas: café (cerejas verdes) ou daninha (caixa YOLO vira máscara com ExG) | colher ou esperar; pulverizar tudo ou só as manchas |
| 16:15 | Apresentações (30) | 4 ou 5 duplas sorteadas, 3 min cada | |
| 16:45 | Fechamento (15) | | |

Em cada bloco o professor mostra a apresentação e depois a turma faz a prática da mesma seção, com outros dados.

Se atrasar, corte nesta ordem:
1. quem já programa pula os passos 1 a 3 da prática 1;
2. o passo 5 da prática 2.2 (limiar);
3. o animal isolado na 2.3.

O mini-projeto não perde tempo.

## 3. Regras de conteúdo e de código

- Todo exemplo é de visão computacional, IA ou Python **aplicados à agropecuária**. Nada de gesso, mineração ou veículos.
- Não dizer que Grajaú tem soja ou eucalipto (não está confirmado): use "região" ou "Maranhão". Bovinocultura e pastagem podem ser ligadas a Grajaú. Imagens podem ser de qualquer lugar.
- Não há seção "opcional": ou entra, ou sai.
- O código é simples, sem gráfico acessório; comente com `#` o que for menos óbvio.
- Toda célula "Pronto" das práticas tem um **Mude e observe**: o aluno muda algo e vê o efeito. As células "Seu" vêm vazias, com uma dica.
- Os notebooks só têm conteúdo para o aluno: nada de falas ou notas do instrutor, `#@param` ou `#@title`.
- Todo notebook começa com **Preparação** e depois **Funções utilitárias**. Na Parte 2, `!pip install -q ultralytics lap` vem antes de tudo.
- Testar sempre com `opencv<5` e em CPU. O plano B offline é obrigatório.
- As figuras dos textos ficam embutidas no markdown como `data:image/png;base64`, para funcionar offline. As equações são LaTeX.
- Um problema que bloqueia o minicurso é corrigido na hora.

## 4. Decisões e por quê

- **Parte 1 enxuta (10/12).** Era 00 + 1.1 + 1.2, com 1h40. Saíram o Otsu, o transecto de 6 fotos e o vídeo do transecto, porque a Parte 2 não usa nada disso e o título do minicurso pede máquina aprendendo. Ficou o que a Parte 2 usa: ExG, matriz e recorte, Python. A decisão do pasto passou a ser numa foto só: com limiar 0,15, 0,20 e 0,30, a mesma foto dá manter, vedar ou reformar. "Quem escolhe o limiar escolhe a decisão" é a ponte para a 2.1.
- **K-means na 2.1.** Serve de contraste: primeiro sem rótulo (os grupos saem sem nome), depois com rótulo (Random Forest).
- **2.2 com transfer learning.** A rede original acerta 7 de 22 folhas de milho do campo. Com uma camada nova (LogisticRegression sobre o vetor de 1280 números) treinada com 10 fotos de campo por doença, acerta 20 de 22, em segundos de CPU. Assim, o "ensinando máquinas" do título é literal na 2.1 e na 2.2. É também onde fica a lição "confiança alta não é acerto" (mudança de domínio).
- **Curral na 2.3.** O vídeo dá a contagem por rastreamento: contar IDs daria 17 para 9 bois, e contar quem cruza a linha dá 9. A decisão é liberar o lote ou recontar.
- **Segmentação na 2.4B.** Pela caixa, a daninha ocupa 32% e a regra manda área total (20 L). Pela folha (ExG > 0,1 dentro da caixa), ocupa 20%, e a aplicação localizada gasta 4,0 L.
- **Zips enxutos (10/12).** `dados_apresentacao` e `dados_praticas` só têm as 3 fotos usadas (de 35 MB e 29,5 MB para 0,7 MB e 1,1 MB). A rede do campus é o maior risco do dia.

## 5. Árvore deste repositório

- `README.md`: página que o QR abre. Tem os links do Colab, os passos para o aluno, a escada "quem faz a regra" e a tabela de seções.
- `CONTEXTO.md`: este arquivo.
- `FONTES_DOS_DADOS.md`: origem e licença de cada dado e modelo (inclui a citação do dataset do curral).
- `requirements.txt`: bibliotecas para rodar fora do Colab (`opencv-python-headless<5`).
- `qr_curso.png`: QR que abre a página do repositório.
- `parte1_processamento_de_imagens/apresentacao.ipynb`: projetado pelo professor, Parte 1.
- `parte1_processamento_de_imagens/praticas.ipynb`: prática da turma, Parte 1 (a Cola de Python fica no fim).
- `parte2_ia_e_visao_computacional/apresentacao.ipynb`: projetado pelo professor, seções 2.1 a 2.4.
- `parte2_ia_e_visao_computacional/praticas.ipynb`: prática da turma, Parte 2.
- `pacotes/dados_apresentacao.zip`: `agrovisao.py` (gráficos longos) e as fotos de drone DSC00260, 290 e 304 (versões da apresentação).
- `pacotes/dados_praticas.zip`: o mesmo, com as versões das fotos usadas nas práticas.
- `pacotes/dados_folhas.zip`: rede MobileNetV2 (`dados/modelos/folhas_plantvillage`), fotos de folhas e `dados/milho_campo` (60 de treino e 22 de teste).
- `pacotes/dados_yolo.zip`: `gado_drone.pt` e fotos de vacas vistas de drone, com o gabarito de contagem.
- `pacotes/dados_curral.zip`: `dados/curral/brete_1..3.mp4`.
- `pacotes/dados_09.zip`: modelos e fotos do café e da daninha (2.4), cerca de 55 MB.
- `ferramentas/rodar_notebook.py`: executa um notebook do zero em CPU, pulando `!pip`, `!wget`, `!unzip` e `!ls`, e lista os erros.
- `ferramentas/reduzir_imagens_saida.py`: converte para JPEG as imagens de saída de um notebook executado, para o HTML do plano B ficar leve.
- `ferramentas/figuras.py`: gera as figuras dos textos (escadas, pixel, K-means, floresta, rede, YOLO). Usa caminhos de `/tmp`: ajuste antes de rodar.
- `ferramentas/montar_milho_campo.py`: como o `milho_campo` foi montado a partir do PlantDoc (remove duplicatas por similaridade).

## 6. O que fica fora deste repositório (de propósito)

O repositório é público e os alunos o abrem. Por isso, até o fim do minicurso, ficam fora:

- **Gabaritos:** `praticas_gabarito.ipynb` das duas partes, com código e respostas. Ficam na pasta do projeto do Pedro (`minicurso/v4_partes/`) e no pendrive.
- **Notebooks executados do plano B** (`plano_b_pendrive/1_projetar_sem_internet/`, em HTML e ipynb): contêm os gabaritos.
- **Roteiro e notas do instrutor:** documento "Material de estudo do apresentador", com falas, perguntas para a turma, respostas e ordem de corte.
- **Slides:** artefato "Ensinando Máquinas a Enxergar o Campo: como funciona o minicurso", com capa, método, agenda e QR.
- **Scripts de montagem** que contêm respostas (`edit.py` e `p1new.py`, na pasta do projeto em `minicurso/_build/`).

## 7. Como testar e regenerar

Testar um notebook do zero, em CPU:
```
python -m venv venv && . venv/bin/activate
pip install -r requirements.txt nbclient ipykernel
mkdir teste && cd teste
for z in dados_praticas dados_folhas dados_yolo dados_curral dados_09; do unzip -qo ../pacotes/$z.zip; done
python ../ferramentas/rodar_notebook.py ../parte2_ia_e_visao_computacional/praticas.ipynb saida.ipynb .
```
Na versão do aluno, os únicos erros esperados são os das células "Seu" vazias: `exg` na Parte 1 e `conf_coco` na Parte 2. Tempos medidos em CPU em 10/12: Parte 1, de 5 a 20 s; Parte 2, apresentação de 50 a 100 s e gabarito de 150 a 180 s. Para a apresentação, use `dados_apresentacao` no lugar de `dados_praticas`.

Refazer um zip: descompacte o atual, troque os arquivos e rode `zip -qrX dados_praticas.zip agrovisao.py dados` (o zip precisa ter `dados/...` na raiz). Faça o commit em `pacotes/`. Os nomes dos zips não podem mudar.

Refazer o plano B:
1. Execute os quatro notebooks completos (duas apresentações e dois gabaritos) com `rodar_notebook.py`.
2. Rode `python ferramentas/reduzir_imagens_saida.py *.ipynb` e `jupyter nbconvert --to html *.ipynb`.
3. Ponha a pasta `katex/` (de `npm install katex`, pasta `dist`) ao lado dos HTML, para as equações funcionarem offline.
4. Copie notebooks, dados descompactados, `agrovisao.py` e `requirements.txt` para uma pasta local de Jupyter.

Refazer o QR:
```
pip install "qrcode[pil]"
python -c "import qrcode; qrcode.make('https://github.com/1PedroGabriel/agrocomp_minicurso').save('qr_curso.png')"
```

O que não pode quebrar:
- Links do Colab: `https://colab.research.google.com/github/1PedroGabriel/agrocomp_minicurso/blob/main/<pasta>/<arquivo>.ipynb`. Não renomeie pastas nem notebooks.
- A Preparação baixa `https://github.com/1PedroGabriel/agrocomp_minicurso/raw/main/pacotes/<zip>`.
- Os horários aparecem nos slides, no roteiro e em "16:15" nas seções 2.4 dos notebooks. Se a agenda mudar, mude nos três lugares.

## 8. Pendências e o que não foi testado

- **Nunca rodou no Colab real** com estes links (só em CPU local, com as mesmas bibliotecas). Testar na sexta, logado, e cronometrar a Preparação.
- **Rede do campus:** cada aluno baixa cerca de 100 MB, e o maior arquivo é o `dados_09.zip` (55 MB, quase todo o modelo do café). Testar no laboratório.
- Os tempos em sala são estimativas.
- O comando `jupyter nbconvert --execute` não foi usado nos testes; os testes usaram `ferramentas/rodar_notebook.py`.
- Material pós-curso: ainda não existe. A ideia é publicar os gabaritos depois das 17h do dia 12 e acrescentar ao README uma seção "Depois do minicurso".
- Lista de presença e certificado: são da organização do evento (SIGAA).
