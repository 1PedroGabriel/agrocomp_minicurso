# Ensinando Máquinas a Enxergar o Campo

Aplicações práticas de IA e visão computacional na agropecuária, com Python e Google Colab. UEMA, Campus Grajaú, 12/12/2026.

<img src="qr_curso.png" width="220" alt="QR code que abre as práticas no Colab">

## Práticas

**[Abrir as práticas no Colab](https://colab.research.google.com/github/1PedroGabriel/agrocomp_minicurso/blob/main/praticas.ipynb)**: um notebook só, com a Parte 1 e a Parte 2 separadas por seções.

1. Abra o link e entre com a sua conta Google (o Colab exige). Não precisa instalar nada.
2. No Colab, vá em **Arquivo > Salvar uma cópia no Drive** e trabalhe na sua cópia.
3. Rode as duas células do topo: **Preparação** (baixa os dados) e **Funções utilitárias**. Se o Colab avisar que o notebook não foi criado pelo Google, clique em **Executar mesmo assim**.
4. Rode célula por célula. **Não use Executar tudo:** o Colab para no primeiro passo Seu ainda incompleto e não roda o resto.
5. Navegue pelas seções no sumário lateral do Colab (ícone de lista, à esquerda). Se a sessão cair (por exemplo, no almoço), rode as duas células do topo de novo e depois a seção em que você está, desde o começo dela.

Apresentação (demonstração de cada seção): [abrir no Colab](https://colab.research.google.com/github/1PedroGabriel/agrocomp_minicurso/blob/main/apresentacao.ipynb).

## Como funciona

Cada problema segue o mesmo caminho: **imagem → informação → decisão**. Cada seção é resolvida primeiro na apresentação; em seguida, faça a prática da mesma seção com outros dados. Em cada passo, mude algo (limiar, número de exemplos, confiança, tamanho da foto), observe o efeito e feche com uma decisão de campo.

Ao longo do dia, a regra passa de nós para a máquina:

| Etapa | Quem faz a regra | Onde |
| --- | --- | --- |
| Limiar | Usuário| Parte 1 |
| K-means | a máquina agrupa os pixels sozinha, sem rótulos | 2.1 |
| Random Forest | a máquina aprende com exemplos que você marca | 2.1 |
| Rede neural pré-treinada + camada nova | aprendeu com 54 mil fotos de laboratório; você treina a última camada com fotos de campo | 2.2 |
| YOLO | rede neural que detecta objetos: bois, cerejas de café, plantas daninhas; na daninha, o ExG estima a máscara de verde dentro das caixas | 2.3 e 2.4 |

## Seções

| Horário | Seção | Pergunta de campo |
| --- | --- | --- |
| | **Parte 1** | |
| 08:10 | 1. A foto vira números (Python, matriz de pixels, ExG e limiar) | manter, vedar ou reformar o pasto? |
| | **Parte 2. IA e visão computacional** | |
| 09:25 | 2.1 Ensine a máquina: mapa de manejo da pastagem (K-means e Random Forest) | onde manter, vedar e adubar ou ir olhar? |
| 10:35 | 2.2 Doença na folha: ensine uma rede neural | chamar o técnico ou não? |
| 13:30 | 2.3 Detecção e contagem de bovinos com YOLO (foto de drone; vídeo do curral nos passos 7 a 9 da prática) | retirar animais? algum animal isolado? liberar o lote ou recontar? |
| 15:00 | 2.4 Mini-projeto individual: café ou daninha | colher o café? pulverizar só as manchas de daninha? |
| 16:45 | Fechamento do minicurso | |

## Arquivos

- `praticas.ipynb` (para fazer) e `apresentacao.ipynb` (demonstração): cada um com a Parte 1 e a Parte 2, separadas por seções.
- `pacotes/`: dados e modelos em zip, baixados pela célula de Preparação (e na seção 2.4). Os dados são públicos. Para executar no Colab, basta a conta Google.
- `FONTES_DOS_DADOS.md`: origem e licença de cada dado e modelo.
- `CONTEXTO.md`: contexto, regras, decisões e como testar (para quem for editar o material).
- `requirements.txt` e `ferramentas/`: para rodar e testar fora do Colab.
- `qr_curso.png`: QR code que abre as práticas no Colab.
