# Fontes dos dados

- `DSC00*.JPG`: fotos de drone sobre pastagem, OpenDroneMap odm_data_aukerman (https://github.com/OpenDroneMap/odm_data_aukerman), CC0. Nas fotos do problema 08 o tamanho foi reduzido para 800 px; o GPS e a data foram mantidos.
- `DJI_00*.JPG`: fotos de drone de algodão recém-emergido, Feng et al., 2023 (https://github.com/AJFeng/Emergence_row_alignment), licença MIT. Reduzidas para 4000 px de largura.
- `*.jpg` de folhas: base PlantVillage (Hughes & Salathé, 2015), https://github.com/spMohanty/PlantVillage-Dataset.
- `s2_*.npz`, `s2_grajau_cor_natural.jpg` e `serie_ndvi_parte*.npz`: Sentinel-2 L2A, bloco 23MLP (Grajaú), Copernicus/ESA, via AWS Open Data. "Contains modified Copernicus Sentinel data 2025-2026".
- Fotos aéreas de bovinos (problema 06): baixadas na hora do Zenodo, registro 14219057, CC BY 4.0.
- `agrovisao.py`: gráficos do minicurso (código próprio).
- `vacas/*.JPG` e `vacas_gabarito.csv`: Annotated Cows in Aerial Images (https://zenodo.org/records/14219057), CC BY 4.0. Seis fotos reduzidas de 4000 para 2400 px; as caixas do CSV foram ajustadas à nova escala.
- `modelos/gado_drone.pt`: cattle-detection-yolov8 (https://huggingface.co/nsagatov1/cattle-detection-yolov8), AGPL-3.0. `yolo26n.pt`: Ultralytics YOLO26n, AGPL-3.0.
- `modelos/cafe_croppie.pt`, `cafe/ramo_*.jpg` e `cafe_gabarito.csv`: Croppie (https://huggingface.co/rgautroncgiar/croppie_coffee_ug), modelo GPL-3.0; fotos CC BY-SA 4.0 (Producers Direct e Alliance Bioversity & CIAT).
- `modelos/daninha_folha_larga.pt`: broadleaf-weed-detector (https://huggingface.co/llama-farm/broadleaf-weed-detector), CC BY 4.0. `daninha/ponto_*.jpg`: fotos de drone do conjunto Roboflow weeds-wf1tx/weeds-uwzed, CC BY 4.0.
