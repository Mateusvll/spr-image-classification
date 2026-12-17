# Limitações e verificações de reprodutibilidade

- Os arquivos foram selecionados pela correspondência de método, nomenclatura de origem e data aproximada, não por execução completa. Não é possível certificar que todos os resultados foram gerados por exatamente estes códigos sem comparar os artefatos e hashes originais.
- **Feature maps:** `CNN/FeaturesMAPS/featuresmaps.ipynb` instancia a rede sem carregar pesos treinados. `CNN/featuresmaps.ipynb` também instancia um modelo sem carregamento explícito. Não foram incluídos como rotinas finais; confirmar qual extrator produziu os mapas usados na dissertação. A análise morfológica de agosto incluída carrega o modelo treinado, mas não comprova a procedência dos arquivos de mapas derivados. Não corrigimos retroativamente a pesquisa. Ver evidências adicionais em `feature_maps_verification.md`.
- **YOLOv8n-CLS: resolvido quanto à origem.** O autor identificou o notebook Colab corrigido, que coincide com os parâmetros e resultados históricos. Foi adaptado ao ambiente local, sem reexecução. Outros notebooks do Colab continuam excluídos.
- **SAM:** confirmar a rotina que gerou as máscaras de `leave/sam_masks` e o checkpoint correspondente.
- **Modelos e dados:** não estão no repositório público. Obter autorização dos responsáveis antes de disponibilizá-los. Não foi aplicada licença ao código sem decisão do autor.
- **Versão metodológica confirmada pelo autor:** a CNNv2 final proposta na dissertação, treinada por 20 épocas, foi empregada nas análises SHAP, na extração de características para os classificadores tradicionais e como arquitetura de classificação dos feature maps. A configuração é compatível com os notebooks selecionados de treinamento da CNN, SHAP e classificação dos mapas. O que permanece pendente é a identidade exata dos arquivos `.keras` (comparação de metadados e hashes); isso não implica uma dúvida sobre a arquitetura ou o número de épocas informado pelo autor. Comparar também a variante do treinamento dos mapas e o gráfico histórico com o artefato final.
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

A versão de arquitetura e seu uso nas etapas indicadas foram confirmados pelo autor em 17/12/2026. O notebook original da pasta CNNv2 também configura 20 épocas e salva `CNNv2/modelo_otimizado.keras`. A confirmação metodológica não demonstra que os arquivos em pastas diferentes tenham pesos idênticos, nem determina qual extrator gerou as imagens `*_mean.png`. Os modelos e as bases continuam externos ao repositório.
