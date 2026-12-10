# Ensinando Máquinas a Enxergar o Campo

Aplicações práticas de IA e visão computacional na agropecuária, com Python e Google Colab. UEMA, Campus Grajaú, 12/12/2026.

<img src="qr_curso.png" width="220" alt="QR code desta página">

## Práticas (para a turma)

| Parte | Abrir no Colab |
| --- | --- |
| Parte 1. A foto vira números | **[Práticas da Parte 1](https://colab.research.google.com/github/1PedroGabriel/agrocomp_minicurso/blob/main/parte1_processamento_de_imagens/praticas.ipynb)** |
| Parte 2. IA e visão computacional | **[Práticas da Parte 2](https://colab.research.google.com/github/1PedroGabriel/agrocomp_minicurso/blob/main/parte2_ia_e_visao_computacional/praticas.ipynb)** |

1. Abra o link e entre com a sua conta Google (o Colab exige). Não precisa instalar nada.
2. Na primeira célula que rodar, o Colab avisa que o notebook não foi criado pelo Google: clique em **Executar mesmo assim**.
3. No Colab, vá em **Arquivo > Salvar uma cópia no Drive** e trabalhe na sua cópia.
4. Rode as duas células do topo: **Preparação** (baixa os dados) e **Funções utilitárias**.
5. Navegue pelas seções no sumário lateral do Colab (ícone de lista, à esquerda). Se a sessão cair (por exemplo, no almoço), rode as duas células do topo de novo.

Apresentações do professor: [Parte 1](https://colab.research.google.com/github/1PedroGabriel/agrocomp_minicurso/blob/main/parte1_processamento_de_imagens/apresentacao.ipynb) e [Parte 2](https://colab.research.google.com/github/1PedroGabriel/agrocomp_minicurso/blob/main/parte2_ia_e_visao_computacional/apresentacao.ipynb).

## Como funciona

Cada problema segue o mesmo caminho: **imagem → informação → decisão**. O professor resolve o problema na apresentação e, em seguida, a turma faz a prática da mesma seção com outros dados. Em cada passo a turma muda algo (limiar, número de exemplos, confiança, tamanho da foto), observa o efeito e fecha com uma decisão de campo.

Ao longo do dia, a regra passa de nós para a máquina:

| Etapa | Quem faz a regra | Onde |
| --- | --- | --- |
| Limiar | nós | Parte 1 |
| K-means | a máquina agrupa os pixels sozinha, sem exemplos | 2.1 |
| Random Forest | a máquina aprende com exemplos que a turma marca | 2.1 |
| Rede neural pré-treinada + camada nova | aprendeu com 54 mil fotos de laboratório; a turma ensina a última camada com fotos de campo | 2.2 |
| YOLO | rede neural que detecta objetos: bois, cerejas de café, plantas daninhas; na daninha, a caixa vira máscara da folha (segmentação) | 2.3 e 2.4 |

## Seções

| Seção | Pergunta de campo |
| --- | --- |
| **Parte 1** | |
| 1. A foto vira números (Python, matriz de pixels, ExG e limiar) | manter, vedar ou reformar o pasto? |
| **Parte 2. IA e visão computacional** | |
| 2.1 A turma ensina a máquina: mapa de manejo da pastagem (K-means e Random Forest) | onde manter, vedar e adubar ou ir olhar? |
| 2.2 Doença na folha: a turma ensina uma rede neural | chamar o técnico ou não? |
| 2.3 Detecção e contagem de bovinos com YOLO (foto de drone e vídeo do curral) | retirar animais? algum animal isolado? liberar o lote ou recontar? |
| 2.4 Mini-projeto em duplas | colher o café? pulverizar só as manchas de daninha? |

## Arquivos

- `parte1_processamento_de_imagens/` e `parte2_ia_e_visao_computacional/`: em cada pasta, `praticas.ipynb` (turma) e `apresentacao.ipynb` (professor).
- `pacotes/`: dados e modelos em zip, baixados pela célula de Preparação (e na seção 2.4). Tudo funciona sem login e sem chave de API.
- `FONTES_DOS_DADOS.md`: origem e licença de cada dado e modelo.
- `CONTEXTO.md`: contexto, regras, decisões e como testar (para quem for editar o material).
- `requirements.txt` e `ferramentas/`: para rodar e testar fora do Colab.
- `qr_curso.png`: QR code que abre esta página.
