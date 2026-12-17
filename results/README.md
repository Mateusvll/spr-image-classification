# Resultados históricos

Os CSVs e matrizes de confusão em kfold/ são cópias dos arquivos agregados originais do Drive, não resultados recalculados. A validação cruzada com imagens completas resultou em 99,33% de acurácia média; máscaras SAM, 93,67%; diferença de 5,67 pontos percentuais, p = 0,00742 (teste t pareado, interpretado como complementar devido à sobreposição dos conjuntos de treinamento). A avaliação experimental de apenas três imagens não sustenta generalização clínica ou industrial.

As saídas de novas execuções ficam em work/, ignorado pelo Git; não sobrescrever estes arquivos.

Os arquivos de `yolo_cls/` são cópias dos resultados originais (22 épocas, acurácia 46,67% no teste e F1 macro 44,04%). O `args.yaml` registra configurações históricas do Colab; não é usado para executar a versão local.
