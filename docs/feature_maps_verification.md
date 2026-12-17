# Verificação da origem dos mapas de características

O autor recorda a redução da quantidade de mapas por meio da média das ativações e acredita ter usado a CNNv2 final de 20 épocas como extratora, sem a saída classificadora. Essa lembrança é compatível com um modelo intermediário cujas saídas são as quatro camadas convolucionais (não é necessário alterar a CNN treinada). A seção 4.6 da dissertação descreve a média dos canais de cada camada para cada imagem: 600 mapas por camada, quatro camadas, total de 2.400 mapas.

Evidências disponíveis:
- Em `CNN/FeaturesMAPS/featuresmaps.ipynb`, encontra-se `fm_mean = fm_all.mean(axis=-1)` e o salvamento de imagens `*_mean.png`. Porém o código instancia a CNN e não carrega os pesos treinados explicitamente.
- A comparação entre `FeaturesMAPS/feature_maps` e `Conjunto CNN/feature_maps` confirmou a correspondência de todos os 2.400 arquivos `*_mean.png` em nome, tamanho e data de modificação: 600 mapas por camada, 120 por classe. Oito pares de amostras (duas classes em cada uma das quatro camadas) apresentaram SHA-256 idêntico. Isso sustenta a origem da base, não a execução exata do extrator.
- Os arquivos `CNNv2/modelo_otimizado.keras`, `FeaturesMAPS/modelo_otimizado.keras`, `Experimentonovo/modelo_otimizado.keras` e `automl/Classicos/modelo_otimizado.keras` têm SHA-256 idêntico. O arquivo na pasta FeaturesMAPS já estava presente em 21/11/2025 antes das datas de modificação dos 2.400 mapas, reforçando a candidatura da CNNv2 final como modelo extrator. A identidade do arquivo não comprova que ele foi carregado pela versão histórica do notebook.
- `CNN/Experimentonovo/Analise_Morfologica_Feature_Maps_SPR.ipynb` carrega um modelo salvo e agrega suas ativações com média dos canais, sendo compatível com a análise morfológica. Não comprova a origem dos arquivos previamente salvos no conjunto combinado.

O modelo candidato foi identificado e a origem da base foi fortemente corroborada; a versão do código e o carregamento efetivo dos pesos durante a extração histórica ainda não estão comprovados. Os resultados originais permanecem intocados. Qualquer futuro extrator adaptado deverá carregar explicitamente o modelo verificado, gerar arquivos em uma nova pasta e ser validado comparando amostras e os resultados. Não apresentar essa reprodução como execução original.

## Classificação dos mapas: versão confirmada pelo autor

O autor confirmou que a classificação dos feature maps utilizou a arquitetura final da CNNv2 proposta na dissertação, com 20 épocas. Os notebooks de [modelos por camada](../notebooks/04_feature_maps/01_layer_models.ipynb) e [treinamento dos 2.400 mapas combinados](../notebooks/04_feature_maps/02_combo_2400_train.ipynb) são compatíveis com essa configuração. A classificação dos mapas (treinamento de uma CNN sobre os mapas salvos) é uma etapa diferente de sua geração (extração e média das ativações). A confirmação não identifica automaticamente o checkpoint usado na geração histórica dos mapas.

## Rotina de reprodução preparada depois da dissertação

O script `scripts/extract_mean_feature_maps.py` **não é o extrator original comprovado**. Ele preserva o princípio da média dos canais e a visualização viridis do candidato histórico, mas exige o modelo treinado e registra seu SHA-256, camadas, versões e quantidade de mapas. A pasta de saída tem de ser nova.

Após instalar as dependências e obter os arquivos autorizados, use a cópia do modelo de `FeaturesMAPS` (SHA-256 idêntico ao de CNNv2) e as imagens simuladas correspondentes. Faça primeiro um teste com uma imagem por classe (20 mapas no total):

```bash
python scripts/extract_mean_feature_maps.py --model "work/FeaturesMAPS/modelo_otimizado.keras" --images "work/FeaturesMAPS/simulated_images" --output "work/reproduced_feature_maps_sample" --limit-per-class 1
```

Compare visualmente e, quando possível, numericamente os mapas com as amostras históricas correspondentes. Somente depois repita sem o limite, usando outro diretório de saída. Com 600 imagens válidas e as quatro camadas esperadas, a saída terá 2.400 mapas. Esse número depende da base fornecida; não é um resultado reexecutado neste pacote.

Os testes unitários com tensores sintéticos passaram. O script não foi executado com TensorFlow ou os pesos treinados; sua equivalência com os mapas históricos ainda não está confirmada.
