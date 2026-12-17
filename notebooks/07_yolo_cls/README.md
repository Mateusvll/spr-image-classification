# YOLOv8n-CLS — experimento original da dissertação

Notebook: `01_yolov8n_cls.ipynb`. A origem foi confirmada no arquivo `YOLO_SPR_CLASSIFICACAO_CORRIGIDO.ipynb` e no diretório de execução original. Foi a única exceção do Colab. O protocolo corresponde à seção 3.9.3 da dissertação: 600 imagens, 480/60/60, 224 × 224, 50 épocas previstas, batch 16, paciência 20, seed 42, CPU, dois workers e as transformações aleatórias explicitamente desativadas no código.

A execução histórica terminou em 22 épocas. O relatório original de teste registra acurácia 0,4667 e F1 macro 0,4404 em 60 imagens.

Os ajustes locais retiram dependências do Colab, não excluem partições anteriores, evitam reutilizar por engano um diretório de treinamento existente e verificam a ordem de classes. As imagens experimentais são fornecidas por pasta local. Não houve novo treinamento.

O arquivo `results/yolo_cls/args.yaml` preserva os argumentos históricos, inclusive os caminhos do ambiente Colab; serve de registro, não de configuração local.
