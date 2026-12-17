# Limitações e verificações de reprodutibilidade

- Os arquivos foram selecionados pela correspondência de método, nomenclatura de origem e data aproximada, não por execução completa. Não é possível certificar que todos os resultados foram gerados por exatamente estes códigos sem comparar os artefatos e hashes originais.
- **Feature maps:** a origem da base está fortemente corroborada pela correspondência dos 2.400 mapas de `FeaturesMAPS/feature_maps` e `Conjunto CNN/feature_maps` (nome, tamanho, modificação e SHA-256 de oito amostras). O modelo de `FeaturesMAPS` tem SHA-256 idêntico ao de CNNv2. O autor recorda, com ressalva, a extração a partir do modelo de 20 épocas sem a camada classificadora. O candidato histórico `FeaturesMAPS/featuresmaps.ipynb` utiliza saídas convolucionais e a média dos canais, mas na versão localizada não carrega explicitamente o modelo treinado. A reprodução posterior faz esse carregamento, sem alegar equivalência já demonstrada. Ver `feature_maps_verification.md`.
- **YOLOv8n-CLS: resolvido quanto à origem.** O autor identificou o notebook Colab corrigido, que coincide com os parâmetros e resultados históricos. Foi adaptado ao ambiente local, sem reexecução. Outros notebooks do Colab continuam excluídos.
- **SAM: origem fortemente corroborada.** As 600 máscaras de `leave/sam_masks`, `CNNv2/simulated_images_sam_faixa` e `Conjunto CNN/simulated_images_sam_faixa` coincidem em nome, tamanho e data de modificação. Dez máscaras amostradas (duas por classe) têm SHA-256 idêntico nas três pastas. O notebook `CNNv2/redesam.ipynb`, incluído como rotina de pré-processamento, usa bounding box vertical, SAM ViT-H e o checkpoint encontrado `sam_vit_h_4b8939.pth`. Os nomes e a cronologia dos arquivos são compatíveis com a rotina. Falta apenas a reexecução e a comparação pixel a pixel para comprovar equivalência completa da geração.
- **Modelos e dados:** não estão no repositório público. Obter autorização dos responsáveis antes de disponibilizá-los. Não foi aplicada licença ao código sem decisão do autor.
- **Versão metodológica confirmada pelo autor:** a CNNv2 final proposta na dissertação, treinada por 20 épocas, foi empregada nas análises SHAP, na extração de características para os classificadores tradicionais e como arquitetura de classificação dos feature maps. A configuração é compatível com os notebooks selecionados de treinamento da CNN, SHAP e classificação dos mapas. A identidade dos arquivos `.keras` foi comparada por SHA-256 fornecido pelo Drive: CNNv2, FeaturesMAPS, Experimentonovo e AutoML compartilham o mesmo arquivo; SHAP corresponde ao arquivo da pasta raiz e é um contêiner diferente. A comparação interna dos tensores de pesos dos contêineres diferentes e a reexecução continuam pendentes. Comparar também a variante do treinamento dos mapas e o gráfico histórico com o artefato final.
- **Execução:** instalar em ambiente separado, copiar apenas dados autorizados para work/, confirmar dependências não pinadas, testar notebook por notebook e comparar com os CSVs e a dissertação. A nova camada de caminhos foi validada apenas estaticamente.
- **Publicação:** a disponibilização de código e resultados agregados não comprova reprodutibilidade integral. Não publicar dados e pesos de terceiros sem consentimento. A documentação registra as limitações remanescentes; não declarar que houve reexecução completa.
- **Verificação da versão organizada:** sintaxe de 21 notebooks (189 células de código) e ausência de saídas gravadas conferidas; quatro testes unitários da média dos canais passaram. TensorFlow, SAM e Ultralytics não estavam instalados no ambiente da conferência, portanto não foram testados em execução real.

## Correspondência da versão CNNv2 final

A confirmação do autor e a inspeção dos notebooks indicam a arquitetura de entrada 224 × 224 × 1, quatro convoluções com 64, 128, 256 e 512 filtros, max pooling, Dense(256), Dropout(0.5) e Dense(5) com softmax. Os códigos selecionados de treinamento abaixo configuram 20 épocas e batch size 32.

| Etapa | Evidência no repositório | Artefato local referenciado |
|---|---|---|
| CNN proposta, imagens simuladas | [01_simulated.ipynb](../notebooks/01_cnn/01_simulated.ipynb) | `Conjunto CNN/Modelos/modelo_otimizado.keras` |
| SHAP | [Treinamento](../notebooks/05_explainability/04_shap_training_set.ipynb) e [inferência](../notebooks/05_explainability/05_shap_single_image.ipynb) | `cnnshap/modelo_otimizado.keras` |
| Classificadores tradicionais | [03_deep_feature_classifiers.ipynb](../notebooks/06_classifiers/03_deep_feature_classifiers.ipynb), que carrega o modelo e extrai as características de `model.layers[-4].output` | `automl/Classicos/modelo_otimizado.keras` |
| Classificação dos mapas médios | [Modelos por camada](../notebooks/04_feature_maps/01_layer_models.ipynb) e [modelo combinado](../notebooks/04_feature_maps/02_combo_2400_train.ipynb), com treinamento próprio | `Conjunto CNN/Modelos_deep/`, incluindo `modelo_combo_2400.keras` |

A versão de arquitetura e seu uso nas etapas indicadas foram confirmados pelo autor em 17/12/2026. O notebook original da pasta CNNv2 também configura 20 épocas e salva `CNNv2/modelo_otimizado.keras`. A confirmação metodológica e a comparação de arquivos são complementares; os hashes dos contêineres distintos não informam, isoladamente, se os respectivos tensores são diferentes. Os modelos e as bases continuam externos ao repositório.

## Conferência de arquivos originais em 17/12/2026

A comparação foi feita sem modificar as pastas originais e sem transferir datasets ou pesos ao GitHub.

| Conjunto de arquivos | Comparação SHA-256 |
|---|---|
| CNNv2, FeaturesMAPS, Experimentonovo e automl/Classicos — `modelo_otimizado.keras` | Os quatro arquivos são idênticos |
| cnnshap e pasta raiz CNN — `modelo_otimizado.keras` | Os dois arquivos são idênticos entre si, porém diferentes do arquivo de CNNv2 |
| Conjunto CNN/Modelos — `modelo_otimizado.keras` | Arquivo distinto dos dois grupos acima |

A igualdade dos hashes comprova a identidade dos arquivos comparados, não que todas as rotinas históricas os tenham carregado durante uma execução específica. Nenhum checkpoint foi disponibilizado no repositório.

### Segmentação SAM orientada por bounding box

O notebook histórico `CNNv2/redesam.ipynb` corresponde a [01_sam_segmentation.ipynb](../notebooks/03_preprocessing/01_sam_segmentation.ipynb). O código suaviza a imagem em escala de cinza com filtro gaussiano 5 × 5, encontra a coluna de menor intensidade média e constrói uma caixa vertical de largura aproximada de 25% da imagem, com altura integral. Essa caixa orienta a predição pelo SAM ViT-H. Entre as máscaras válidas (área mínima de 0,5% da imagem), o código escolhe a de menor intensidade média e salva a máscara binária com o sufixo `_faixa_sam.png`.

O checkpoint referenciado existe na pasta original, e as três cópias da base de 600 máscaras coincidiam nos metadados para todas as cinco classes; duas amostras de cada classe também tiveram hashes idênticos. A correspondência sustenta fortemente a procedência da base utilizada no K-Fold. A rotina não foi reexecutada nesta conferência, e não se declara que cada pixel tenha sido reproduzido.
