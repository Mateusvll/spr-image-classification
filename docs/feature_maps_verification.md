# Verificação da origem dos mapas de características

O autor recorda a redução da quantidade de mapas por meio da média das ativações. A seção 4.6 da dissertação descreve a média dos canais de cada camada para cada imagem: 600 mapas por camada, quatro camadas, total de 2.400 mapas.

Evidências disponíveis:
- Em `CNN/FeaturesMAPS/featuresmaps.ipynb`, encontra-se `fm_mean = fm_all.mean(axis=-1)` e o salvamento de imagens `*_mean.png`. Porém o código instancia a CNN e não carrega os pesos treinados explicitamente.
- O diretório `CNN/Conjunto CNN/feature_maps` possui as quatro pastas conv_1 a conv_4, subpastas de cinco classes e, na classe 1.33 da conv_1 inspecionada, 120 arquivos com nomes `*_mean.png`. Isso confirma a organização da base, não os pesos utilizados na sua geração.
- `CNN/Experimentonovo/Analise_Morfologica_Feature_Maps_SPR.ipynb` carrega um modelo salvo e agrega suas ativações com média dos canais, sendo compatível com a análise morfológica. Não comprova a origem dos arquivos previamente salvos no conjunto combinado.

Não foi possível confirmar qual extrator gerou os mapas históricos. Os resultados originais permanecem intocados. Qualquer futuro extrator adaptado deverá carregar explicitamente o modelo verificado, gerar arquivos em uma nova pasta e ser validado comparando amostras e os resultados. Não apresentar essa reprodução como execução original.

## Classificação dos mapas: versão confirmada pelo autor

O autor confirmou que a classificação dos feature maps utilizou a arquitetura final da CNNv2 proposta na dissertação, com 20 épocas. Os notebooks de [modelos por camada](../notebooks/04_feature_maps/01_layer_models.ipynb) e [treinamento dos 2.400 mapas combinados](../notebooks/04_feature_maps/02_combo_2400_train.ipynb) são compatíveis com essa configuração. A classificação dos mapas (treinamento de uma CNN sobre os mapas salvos) é uma etapa diferente de sua geração (extração e média das ativações). A confirmação não identifica automaticamente o checkpoint usado na geração histórica dos mapas.

## Rotina de reprodução preparada depois da dissertação

O script `scripts/extract_mean_feature_maps.py` **não é o extrator original comprovado**. Ele preserva o princípio da média dos canais e a visualização viridis do candidato histórico, mas exige o modelo treinado e registra seu SHA-256, camadas, versões e quantidade de mapas. A pasta de saída tem de ser nova.

Após instalar as dependências e obter os arquivos autorizados, faça primeiro um teste com uma imagem por classe (20 mapas no total):

```bash
python scripts/extract_mean_feature_maps.py --model "work/Conjunto CNN/Modelos/modelo_otimizado.keras" --images "work/Conjunto CNN/simulated_images" --output "work/reproduced_feature_maps_sample" --limit-per-class 1
```

Compare visualmente e, quando possível, numericamente os mapas com as amostras históricas correspondentes. Somente depois repita sem o limite, usando outro diretório de saída. Com 600 imagens válidas e as quatro camadas esperadas, a saída terá 2.400 mapas. Esse número depende da base fornecida; não é um resultado reexecutado neste pacote.

Os testes unitários com tensores sintéticos passaram. O script não foi executado com TensorFlow ou os pesos treinados; sua equivalência com os mapas históricos ainda não está confirmada.
