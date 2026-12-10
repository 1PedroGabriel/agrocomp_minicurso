# Ensinando Máquinas a Enxergar o Campo

Aplicações práticas de IA e visão computacional na agropecuária, com Python e Google Colab. UEMA, Campus Grajaú, 12/12/2026.

<img src="qr_curso.png" width="220" alt="QR code desta página">

## Práticas (para a turma)

| Parte | Abrir no Colab |
| --- | --- |
| Parte 1. Processamento de imagens (com um pouco de IA) | **[Práticas da Parte 1](https://colab.research.google.com/github/1PedroGabriel/agrocomp_minicurso/blob/main/parte1_processamento_de_imagens/praticas.ipynb)** |
| Parte 2. IA e visão computacional | **[Práticas da Parte 2](https://colab.research.google.com/github/1PedroGabriel/agrocomp_minicurso/blob/main/parte2_ia_e_visao_computacional/praticas.ipynb)** |

1. Abra o link. Não precisa instalar nada.
2. No Colab, vá em **Arquivo > Salvar uma cópia no Drive** e trabalhe na sua cópia.
3. Rode as duas células do topo: **Preparação** (baixa os dados) e **Funções utilitárias**.
4. Navegue pelas seções no sumário lateral do Colab (ícone de lista, à esquerda).

Apresentações do professor: [Parte 1](https://colab.research.google.com/github/1PedroGabriel/agrocomp_minicurso/blob/main/parte1_processamento_de_imagens/apresentacao.ipynb) e [Parte 2](https://colab.research.google.com/github/1PedroGabriel/agrocomp_minicurso/blob/main/parte2_ia_e_visao_computacional/apresentacao.ipynb).

## Como funciona

Cada problema segue o mesmo caminho: **imagem → informação → decisão**. O professor resolve o problema na apresentação e, em seguida, a turma faz a prática da mesma seção com outros dados, termina com uma atividade e responde uma pergunta sobre a decisão de campo.

Ao longo do dia, a regra passa de nós para a máquina:

| Etapa | Quem faz a regra | Onde |
| --- | --- | --- |
| Limiar | nós | 1.1 e 1.2 |
| Otsu e K-means | o algoritmo escolhe o limiar ou agrupa os pixels, sem exemplos | 1.2 |
| Random Forest | a máquina aprende com exemplos que a turma marca | 2.1 |
| Rede neural pré-treinada | aprendeu com 54 mil fotos de folhas | 2.2 |
| YOLO | rede neural que detecta objetos: bois, cerejas de café, plantas daninhas | 2.3 e 2.4 |

## Seções

| Seção | Pergunta de campo |
| --- | --- |
| **Parte 1. Processamento de imagens (com um pouco de IA)** | |
| 00. Python e os pacotes do dia | quantos animais tirar de cada piquete? |
| 1.1 Imagem como matriz | quanto da foto é vegetação? |
| 1.2 Cobertura verde da pastagem | manter, vedar ou reformar o pasto? |
| **Parte 2. IA e visão computacional** | |
| 2.1 A turma ensina a máquina: mapa de manejo da pastagem | onde manter, vedar e adubar ou ir olhar? |
| 2.2 Doença na folha com uma rede neural pré-treinada | aplicar fungicida ou confirmar antes? |
| 2.3 Detecção e contagem de bovinos com YOLO | retirar animais? algum animal isolado? |
| 2.4 Mini-projeto em duplas | colher o café? pulverizar só as manchas de daninha? |

## Arquivos

- `parte1_processamento_de_imagens/` e `parte2_ia_e_visao_computacional/`: em cada pasta, `praticas.ipynb` (turma) e `apresentacao.ipynb` (professor).
- `pacotes/`: dados e modelos em zip, baixados pela célula de Preparação (e na seção 2.4). Tudo funciona sem login e sem chave de API.
- `FONTES_DOS_DADOS.md`: origem e licença de cada dado e modelo.
- `qr_curso.png`: QR code que abre esta página.
