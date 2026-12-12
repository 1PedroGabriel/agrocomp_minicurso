# Contexto do minicurso (para quem for editar este repositório, pessoa ou IA)

Atualizado em 12/12/2026. A estrutura está **congelada**: mude só o que o Pedro pedir.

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
| 15:00 | **2.4** (105) | Mini-projeto individual: café (cerejas verdes) ou daninha (caixa YOLO vira máscara com ExG) | colher ou esperar; pulverizar tudo ou só as manchas |
| 16:45 | Fechamento (15) | | |

Em cada bloco o professor mostra a apresentação e depois a turma faz a prática da mesma seção, com outros dados.

A programação oficial permanece das 8h às 17h. A meta de concluir perto das 15h depende do ritmo de execução. Mantenha todos os passos e antecipe os blocos conforme o andamento, sem apresentações individuais.

## 3. Regras de conteúdo e de código

- **Linguagem que leigo entende.** Evite termos técnicos de campo ou de computação que um leigo não conheça. Ex.: "divisão do pasto" em vez de "piquete" (variáveis `divisoes`, `area_divisao_ha`). Sem "a turma", "o professor", "o aluno" no texto do aluno: use imperativo ou "você". Nunca "aula".
- Todo exemplo é de visão computacional, IA ou Python **aplicados à agropecuária**. Nada de gesso, mineração ou veículos.
- Não dizer que Grajaú tem soja ou eucalipto (não está confirmado): use "região" ou "Maranhão". Bovinocultura e pastagem podem ser ligadas a Grajaú. Imagens podem ser de qualquer lugar.
- Não há seção "opcional": ou entra, ou sai.
- O código é simples, sem gráfico acessório; comente com `#` o que for menos óbvio.
- Toda célula "Pronto" das práticas tem um **Mude e observe**: o aluno muda algo e vê o efeito. As células "Seu" vêm vazias, com uma dica.
- Os notebooks só têm conteúdo para o aluno: nada de falas ou notas do instrutor, `#@param` ou `#@title`.
- São dois notebooks na raiz, `apresentacao.ipynb` e `praticas.ipynb`, cada um com a Parte 1 e a Parte 2 separadas por seções (cabeçalhos H1). Cada um começa com um índice com horários, depois uma única **Preparação** (o `pip` do YOLO com `opencv<5` e os downloads, feitos uma vez só) e depois **Funções utilitárias**. A 2.4 baixa o próprio pacote (`dados_09.zip`).
- A Preparação confere a integridade de cada ZIP com `unzip -tq`. Um ZIP completo na pasta é descompactado sem download (plano B). Um pacote ausente ou incompleto é baixado para uma pasta temporária, conferido e só então movido para o nome definitivo. A 2.4 usa a mesma função para `dados_09.zip`.
- As células "Seu" mais longas vêm com o esqueleto pronto e a linha central marcada com `SEU` (2.3 passo 6, 2.4 A2 e B2).
- Testar sempre com `opencv<5` e em CPU. O plano B offline é obrigatório.
- As figuras dos textos ficam embutidas no markdown como `data:image/png;base64`, para funcionar offline. As equações são LaTeX.
- Um problema que bloqueia o minicurso é corrigido na hora.

## 4. Decisões e por quê

- **Conferência de 12/12.** Na 2.1, a legenda vermelha pede verificação no campo. Na 2.2, as sete imagens de milho reaparecem nas 22 usadas na comparação. Os rótulos são aproximados e é preciso um novo conjunto para avaliar as escolhas de quantidade e confiança. Na 2.3, na foto de 19 bovinos, os limiares 0,35 e 0,80 dão 18 e 15 detecções. Volte a 0,35 para a lotação. Na 2.4, a máscara de verde pode incluir capim e a dose é simulada.

- **Parte 1 enxuta (10/12).** Era 00 + 1.1 + 1.2, com 1h40. Saíram o Otsu, o transecto de 6 fotos e o vídeo do transecto, porque a Parte 2 não usa nada disso e o título do minicurso pede máquina aprendendo. Ficou o que a Parte 2 usa: ExG, matriz e recorte, Python. A decisão do pasto passou a ser numa foto só: com limiar 0,15, 0,20 e 0,30, a mesma foto dá manter, vedar ou reformar. "Quem escolhe o limiar escolhe a decisão" é a ponte para a 2.1.
- **K-means na 2.1.** Serve de contraste: primeiro sem rótulo (os grupos saem sem nome), depois com rótulo (Random Forest).
- **2.2 com transfer learning.** A rede original acerta 7 de 22 folhas de milho do campo. Com uma camada nova (LogisticRegression sobre o vetor de 1280 números) treinada com 10 fotos de campo por doença, acerta 20 de 22, em segundos de CPU. Assim, o "ensinando máquinas" do título é literal na 2.1 e na 2.2. É também onde fica a lição "confiança alta não é acerto" (mudança de domínio).
- **Curral na 2.3.** O vídeo dá a contagem por rastreamento: contar IDs daria 17 para 9 bois, e contar quem cruza a linha dá 9. A decisão é liberar o lote ou recontar.
- **Segmentação na 2.4B.** Pela caixa, a daninha ocupa 32% e a regra manda área total (20 L). Pela folha (ExG > 0,1 dentro da caixa), ocupa 20%, e a aplicação localizada gasta 4,0 L.
- **Partes 1 e 2 juntas em cada notebook (10/12, pedido do Pedro).** Parte 1 e Parte 2 ficam no mesmo `apresentacao.ipynb` e no mesmo `praticas.ipynb`, sem trocar de notebook no meio do dia. As pastas `parte1_...` e `parte2_...` saíram do repositório (estão no histórico do git). Na apresentação, `calcular_exg` é definida uma vez (seção 1, passo 5). Na prática, a 2.1 traz uma cópia pronta, porque a da seção 1 é escrita pelo aluno e pode estar incompleta.
- **Sem passos "Extra" (10/12).** O passo 6 da 2.2 usa as fotos de soja sadia e tomate com septoriose de dados_folhas.zip. Troque o índice da foto para comparar os erros da rede original no computador. O A4 e o B4 do mini-projeto saíram para caber no tempo.
- **Curral mais rápido (10/12).** Saiu o teste com `conf=0.5`, e no passo 9 só se contam os dois vídeos que faltam. Medido em CPU: de cerca de 146 s para cerca de 108 s de espera. Reduzir o `imgsz` foi testado e descartado, porque muda as contagens (o brete_1 passaria de 9 para 10).
- **Zips enxutos (10/12).** `dados_apresentacao` e `dados_praticas` só têm as 3 fotos usadas (de 35 MB e 29,5 MB para 0,7 MB e 1,1 MB). A rede do campus é o maior risco do dia.
- **Uso do aluno (10/12 noite).** Sem "Executar tudo" (o Colab para no primeiro Seu incompleto): aviso no índice, no README e na Cola. O passo 2 da prática 2.3 tem esqueleto com `classes=[19]` (sem isso o modelo padrão conta todos os objetos). Os dois passos Pronto que dependem de um Seu (Parte 1 passo 6, 2.3 passo 3) dizem isso no texto. O QR abre direto as práticas no Colab. Os downloads da Preparação vão do GitHub para a máquina do Google, não pela rede do campus.
- **Auditoria 2 (10/12 noite).** `calcular_exg` é escrita pelo aluno na seção 1 (passo Seu) e repetida pronta na 2.1 e no B1 da 2.4, para cada seção rodar sozinha depois de uma queda de sessão; por isso não foi para Funções utilitárias. O pip mantém `opencv-python<5` e `opencv-python-headless<5` juntos de propósito: o Colab já traz os dois, e fixar só um deixaria o outro livre para trazer o OpenCV 5. O passo 9 da 2.3 tem uma célula pronta com `Video(..., embed=True)`. Nas células A2 e B2 da 2.4, o `...` cai num `round(...)` e falha na hora.
- **2.3 e 2.4 (10/12 noite).** Na 2.4, cada pessoa escolhe café ou daninha e trabalha individualmente no próprio lugar. As respostas ficam no notebook. Não há apresentação oral nem sorteio de participantes. Na 2.3, o modelo genérico (YOLO26n, COCO) não acha os bois de drone porque os vê como "bird" (testado nas 6 fotos, imgsz 640 a 1920, conf a partir de 0,01: 0 "cow" nas 4 fotos de rebanho); a apresentação mostra isso e os títulos dizem "modelo genérico (fotos do chão)" e "modelo ajustado com fotos de drone", não "novo contra antigo". O vídeo do curral é o passo 6 da apresentação e os passos 7 a 9 da prática, com linha própria no índice.
- **Vídeo anotado do curral (10/12 noite, pedido do Pedro).** `contar_passagem(..., saida="x.mp4")` grava cada quadro com caixas, ID, linha e contador (custo medido: +1 s); `agrovisao.mostrar_video` converte para H.264 com ffmpeg (640 px, cerca de 2 a 4 MB) e toca com `Video(embed=True)` (sem embed o Colab não toca arquivo local). Apresentação: passo 6 da 2.3. Prática: passo 8 (brete_2) e passo 9 (o laço grava `*_contado.mp4`; a célula seguinte mostra os vídeos dos lotes com divergência).
- **Random Forest da 2.1: teste honesto (decisão do Pedro, 11/12).** Mantido o exercício; um passo novo deixa um retângulo de cada classe fora do treino (apresentação: 96%, 60% e 73%; gabarito da prática: 64% e 54% com os retângulos de referência). `class_weight="balanced"` não entrou: no teste honesto quase não muda a acurácia (73,1% → 72,7%). Medição original: Divisão aleatória de pixels: 94,1% (recall boa/fraca/solo 95/96/83); com `class_weight="balanced"`: 93,4% (95/92/94). Deixando um retângulo inteiro de cada classe fora do treino: 96%, 60% e 73% (média ~77%), porque pixels vizinhos no treino e no teste inflam o número. `atributos` já é float32 (38 MB), não float64.
- **Prática 2.1 com atributos prontos (11/12, aprovado pelo Pedro).** A célula de ExG, textura e `atributos` vem pronta ("rode sem alterar"), logo depois dos retângulos. O aluno escolhe os retângulos, treina, lê a matriz e o mapa.
- **Prática 2.1 com treino e mapas prontos (11/12).** O exercício pede pelo menos dois retângulos separados por classe. Uma célula confere as coordenadas e a ausência de sobreposição, treina os modelos de cinco e três classes e mostra os dois mapas e a matriz do modelo de cinco classes. O teste com retângulos reservados usa sempre as cinco classes. A decisão vem da comparação do mesmo trecho da estrada nos dois mapas.
- **Revisão final dos notebooks (11/12).** Na 2.2, a apresentação compara a rede original com 38 classes, a rede original limitada às duas doenças e a camada nova nas mesmas 22 fotos. A dica da prática indica as duas substituições de `campo` por `milho`. Na 2.3, o YOLO26n genérico e o YOLOv8n de drone diferem em versão e treino, a prática conserva a resolução ao escolher o limiar e refazer a lotação, e o trecho do curral importa o YOLO para iniciar direto pelo vídeo. A decisão sobre os lotes usa `pulo=1`. A 2.4 usa a escala de 0 a 100 para o percentual do café. Os sumários listam as atividades e o fechamento.
- **Revisão para apresentação (11/12).** A prática e o gabarito têm link para a apresentação no início. O ExG indica verde relativo e pode variar com a iluminação. Na simulação, 50% entra em vedar e adubar e 75% entra em manter. A figura da Random Forest ilustra a média das probabilidades por classe. Na 2.2, a influência do fundo é uma hipótese e o extrator fica fixo. Na 2.3, o passo 9 usa a linha do passo 8 e reaproveita o vídeo do lote 2. Use todos os quadros para decidir. Com linha 0,5, confira os lotes 1 e 2. Com 0,7, confira o lote 3.
- **Café (2.4A).** A função `comparar_cafe` usa a imagem original e as caixas da mesma previsão. A apresentação compara os ramos 1 e 2. Na prática, escolha de 1 a 6. Com confiança 0,25, o modelo estima 200 verdes em 461 (43,4%) e a referência manual registra 226 em 509 (44,4%). O talhão e o limite de 20% são simulados.

## 5. Árvore deste repositório

- `README.md`: página do repositório. Tem o link do Colab, os passos para o aluno, a escada "quem faz a regra" e a tabela de seções com horários.
- `CONTEXTO.md`: este arquivo.
- `apresentacao.ipynb`: projetado pelo professor. Índice, Preparação, Funções, Parte 1 (seção 1) e Parte 2 (seções 2.1 a 2.4).
- `praticas.ipynb`: prática da turma, com a mesma ordem; a Cola de Python fica no fim.
- `praticas_gabarito.ipynb`: cópia resolvida da prática, com respostas comentadas e os dois temas do mini-projeto, publicada a pedido do Pedro.
- `FONTES_DOS_DADOS.md`: origem e licença de cada dado e modelo (inclui a citação do dataset do curral).
- `requirements.txt`: bibliotecas para rodar fora do Colab (`opencv-python-headless<5`).
- `qr_curso.png`: QR que abre direto `praticas.ipynb` no Colab. A abertura da apresentação incorpora a mesma imagem em base64 e traz o link clicável.
- `pacotes/dados_apresentacao.zip`: `agrovisao.py` (gráficos longos) e as fotos de drone DSC00260, 290 e 304 (versões da apresentação).
- `pacotes/dados_praticas.zip`: o mesmo, com as versões das fotos usadas nas práticas.
- `pacotes/dados_folhas.zip`: rede MobileNetV2 (`dados/modelos/folhas_plantvillage`), fotos de folhas e `dados/milho_campo` (60 de treino e 22 de teste).
- `pacotes/dados_yolo.zip`: `gado_drone.pt`, `yolo26n.pt` (modelo padrão, usado na 2.3 e no curral) e fotos de vacas vistas de drone, com o gabarito de contagem.
- `pacotes/dados_curral.zip`: `dados/curral/brete_1..3.mp4`.
- `pacotes/dados_09.zip`: modelos e fotos do café e da daninha (2.4), 52 MB.
- `ferramentas/rodar_notebook.py`: executa um notebook do zero em CPU, pulando as linhas de `pip`, `wget`, `unzip` e `ls`, e lista os erros.
- `ferramentas/reduzir_imagens_saida.py`: converte para JPEG as imagens de saída de um notebook executado, para o HTML do plano B ficar leve.
- `ferramentas/figuras.py`: gera as figuras dos textos (escadas, pixel, K-means, floresta, rede, YOLO). Usa caminhos de `/tmp`: ajuste antes de rodar.
- `ferramentas/montar_milho_campo.py`: como o `milho_campo` foi montado a partir do PlantDoc (remove duplicatas por similaridade).

## 6. Gabarito e materiais que ficam fora do repositório

O repositório é público. A prática para preencher continua em `praticas.ipynb`, que é o arquivo aberto pelo QR. O Pedro pediu a publicação do gabarito em `praticas_gabarito.ipynb` como arquivo separado. Ficam fora:

- **Notebooks executados do plano B** (`plano_b_pendrive/1_projetar_sem_internet/`, em HTML e ipynb): contêm os gabaritos.
- **Roteiro e notas do instrutor:** documento "Material de estudo do apresentador", com falas, perguntas para a turma, respostas e ordem de corte.
- **Slides:** artefato "Ensinando Máquinas a Enxergar o Campo: como funciona o minicurso", com capa, método, agenda e QR.
- **Scripts de montagem** que contêm respostas (`edit.py`, `p1new.py`, `p3fix.py` e `p4merge.py`, na pasta do projeto em `minicurso/_build/`).

## 7. Como testar e regenerar

Testar um notebook do zero, em CPU:
```
python -m venv venv && . venv/bin/activate
pip install -r requirements.txt nbclient ipykernel
mkdir teste && cd teste
for z in dados_praticas dados_folhas dados_yolo dados_curral dados_09; do unzip -qo ../pacotes/$z.zip; done
python ../ferramentas/rodar_notebook.py ../praticas.ipynb saida.ipynb .
```
Na versão do aluno, os erros esperados são os dos passos "Seu" ainda não feitos ou das células que dependem deles: `exg` (seção 1), `ellipsis` e `conf_boi` (2.3), e `ellipsis` (2.4, A2 e B2). Na 2.1, o treino e o teste mostram um aviso enquanto `exemplos` estiver em branco. Tempos medidos em CPU em 10/12, com opencv 4.14: apresentação cerca de 1 min, prática cerca de 1 min e gabarito de 2,5 min. Para a apresentação, use `dados_apresentacao` no lugar de `dados_praticas`.

Refazer um zip: descompacte o atual, troque os arquivos e rode `zip -qrX dados_praticas.zip agrovisao.py dados` (o zip precisa ter `dados/...` na raiz). Faça o commit em `pacotes/`. Os nomes dos zips não podem mudar.

Refazer o plano B:
1. Execute `apresentacao.ipynb` e `praticas_gabarito.ipynb` com `rodar_notebook.py`.
2. Rode `python ferramentas/reduzir_imagens_saida.py *.ipynb` e `jupyter nbconvert --to html *.ipynb`.
3. Ponha a pasta `katex/` (de `npm install katex`, pasta `dist`) ao lado dos HTML, para as equações funcionarem offline.
4. Copie notebooks, dados descompactados, `agrovisao.py` e `requirements.txt` para uma pasta local de Jupyter.

Refazer o QR:
```
pip install "qrcode[pil]"
python -c "import qrcode; qrcode.make('https://colab.research.google.com/github/1PedroGabriel/agrocomp_minicurso/blob/main/praticas.ipynb').save('qr_curso.png')"
```

O que não pode quebrar:
- Links do Colab: `https://colab.research.google.com/github/1PedroGabriel/agrocomp_minicurso/blob/main/praticas.ipynb` e `.../apresentacao.ipynb`. Não renomeie nem mova os notebooks.
- A Preparação baixa `https://github.com/1PedroGabriel/agrocomp_minicurso/raw/main/pacotes/<zip>`.
- O mini-projeto individual vai das 15h às 16h45. O fechamento vai das 16h45 às 17h. Mantenha os horários consistentes nos notebooks e no README.

## 8. Pendências e o que não foi testado

- **Nunca rodou no Colab real** com estes links (só em CPU local, com as mesmas bibliotecas). Testar na sexta, logado, e cronometrar a Preparação.
- **Rede do campus:** cada aluno baixa cerca de 95 MB (42 MB na Preparação e 52 MB do `dados_09.zip` na 2.4), mas o download vai do GitHub direto para a máquina do Google: a rede do campus carrega a página do Colab e os resultados. Testar no laboratório.
- Os tempos em sala são estimativas.
- O tempo da Preparação no Colab (pip do YOLO e downloads) não foi medido; aqui, baixar e descompactar os 4 zips leva poucos segundos, e o pip do YOLO costuma levar cerca de 1 minuto no Colab.
- Os testes usaram `ferramentas/rodar_notebook.py`.
- Material pós-curso: o gabarito já está no repositório a pedido do Pedro. A seção "Depois do minicurso" do README ainda é uma ideia.
- Lista de presença e certificado: são da organização do evento (SIGAA).
