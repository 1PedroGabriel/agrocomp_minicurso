# Fontes dos dados

- `DSC00260.JPG`, `DSC00290.JPG` e `DSC00304.JPG`: fotos de drone sobre um campo de gramíneas (Aukerman Park, Ohio, EUA, 29/06/2016), OpenDroneMap odm_data_aukerman (https://github.com/OpenDroneMap/odm_data_aukerman), CC0. Reduzidas para 1600 ou 800 px de largura.
- `folhas/tomate_*.jpg`, `batata_*.jpg` e `soja_sadia.jpg` (fotos de laboratório): base PlantVillage (Hughes & Salathé, 2015), https://github.com/spMohanty/PlantVillage-Dataset, CC BY-SA 3.0.
- `folhas/campo_*.jpg` e `folhas/milho_*.jpg` (fotos de campo): PlantDoc (Singh et al., 2020), https://github.com/pratikkayal/PlantDoc-Dataset, CC BY 4.0. Reduzidas para no máximo 800 px.
- `milho_campo/` (problema e prática 2.2): 60 fotos de treino (30 de ferrugem comum, 30 de helmintosporiose, da parte *train* do PlantDoc, sem duplicatas nem marca d'água de banco de imagens) e 22 de teste (parte *test*), reduzidas para no máximo 400 px. PlantDoc (Singh et al., 2020), CC BY 4.0. A lista com o arquivo de origem de cada foto está em `milho_campo_origem.txt`, no pacote dados_folhas.zip.
- `modelos/folhas_plantvillage/`: plantvillage-mobilenetv2 (https://huggingface.co/neghani/plantvillage-mobilenetv2), MobileNetV2 ajustada para 38 classes, Apache 2.0.
- `agrovisao.py`: gráficos do minicurso (código próprio).
- `vacas/*.JPG` e `vacas_gabarito.csv`: Annotated Cows in Aerial Images (https://zenodo.org/records/14219057), CC BY 4.0. Seis fotos reduzidas de 4000 para 2400 px; as caixas do CSV foram ajustadas à nova escala.
- `modelos/gado_drone.pt`: cattle-detection-yolov8 (https://huggingface.co/nsagatov1/cattle-detection-yolov8), AGPL-3.0. `yolo26n.pt`: Ultralytics YOLO26n, AGPL-3.0.
- `modelos/cafe_croppie.pt`, `cafe/ramo_*.jpg` e `cafe_gabarito.csv`: Croppie (https://huggingface.co/rgautroncgiar/croppie_coffee_ug), modelo GPL-3.0; fotos CC BY-SA 4.0 (Producers Direct e Alliance Bioversity & CIAT).
- `modelos/daninha_folha_larga.pt`: broadleaf-weed-detector (https://huggingface.co/llama-farm/broadleaf-weed-detector), CC BY 4.0. `daninha/ponto_*.jpg`: fotos de drone do conjunto Roboflow weeds-wf1tx/weeds-uwzed, CC BY 4.0.

## Vídeos do curral (2.3)

- `curral/brete_1.mp4`, `brete_2.mp4`, `brete_3.mp4`: vídeos de celular (848 × 480, 30 quadros/s) de bois Brangus saindo do brete, Estância La Cordillera, Rivera (Uruguai); 9, 9 e 8 animais. Vídeos Toros5, Toros6 e Toros7 do conjunto, sem alteração. dos Santos, Ernesto; Guterrez, Bruna; Bedin, Ricardo (2025), “Counting cattle Dataset: Supporting livestock Multi Objetct Tracking”, Mendeley Data, V1, doi: 10.17632/dk54zg67dd.1. CC BY 4.0.
