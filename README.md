# Ensinando Máquinas a Enxergar o Campo

Minicurso de visão computacional e IA aplicadas à agropecuária, com Python e Google Colab. UEMA, Campus Grajaú, 12/12/2026.

## Comece aqui

<img src="qr_praticas.png" width="240" alt="QR code que abre as práticas no Colab">

**[Abrir as práticas no Colab](https://colab.research.google.com/github/1PedroGabriel/agrocomp_minicurso/blob/main/praticas.ipynb)**

1. Abra o link (ou aponte a câmera para o QR code). Não precisa instalar nada.
2. No Colab, vá em **Arquivo > Salvar uma cópia no Drive** e trabalhe na sua cópia.
3. Rode as duas células do topo: **Preparação** (baixa os dados) e **Funções utilitárias**.
4. Abra a seção do problema pelo sumário lateral do Colab (ícone de lista, à esquerda). As seções são independentes.

## Como funciona

Cada problema segue o mesmo caminho: **imagem → informação → decisão**. Uma foto de drone ou uma cena de satélite vira uma medida (cobertura verde, NDVI, plantas por linha, bois contados), e a medida vira uma decisão de campo.

Em cada módulo, o professor resolve o problema na apresentação e, em seguida, a turma faz a prática da mesma seção: os mesmos passos com outros dados, mais uma atividade em que você escolhe um parâmetro, compara métodos ou treina o próprio modelo, e uma pergunta final sobre a decisão.

A IA cresce ao longo do dia:

| Etapa | O que é | Onde |
| --- | --- | --- |
| Limiar | a regra é escrita por nós | 01 e 02 |
| K-means | agrupa pixels e curvas parecidos, sem rótulos | 02 e 06 |
| Random Forest | aprende a regra com exemplos rotulados | 03 |
| YOLO | rede neural pré-treinada que detecta objetos: bois, cerejas de café, plantas daninhas | 05 e 08 |

## Seções

| Seção | Pergunta |
| --- | --- |
| 00. Python e os pacotes do dia | quantos animais tirar de cada piquete? |
| 01. Imagem como matriz | quanto da foto é vegetação? |
| 02. Cobertura verde da pastagem | manter, vedar ou reformar o pasto? |
| 03. Mapa de manejo da pastagem | onde está cada zona de manejo? |
| 04. Falhas de stand por imagem de drone | replantar ou não? |
| 05. Detecção e contagem de bovinos com YOLO | retirar animais? algum animal isolado? |
| 06. NDVI em volta de Grajaú por satélite | por onde começar a visita? |
| 07. De uma pasta de fotos a um mapa | quais pontos visitar? |
| 08. Mini-projeto em duplas | colher o café? pulverizar só as manchas de daninha? |
| Opcional. Série temporal de NDVI das lavouras | qual talhão visitar primeiro? |
| Opcional 03. Severidade de doença em folha | aplicar ou monitorar? |
| Opcional 04. Contagem de sementes | a semeadora está regulada? |

## Arquivos

- `praticas.ipynb`: o notebook das práticas.
- `apresentacao.ipynb`: o notebook que o professor projeta.
- `pacotes/`: os dados e os modelos em zip, baixados pela célula de Preparação (e na seção 09). Tudo funciona sem depender de outros sites.
- `FONTES_DOS_DADOS.md`: origem e licença de cada dado.
- `qr_praticas.png`: o QR code das práticas.
