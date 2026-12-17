# SPR Image Classification

**Deep learning for refractive-index recognition in surface plasmon resonance (SPR) images**

Repositório da dissertação de mestrado de **Mateus Victor de Lira Lopes**, desenvolvida no Programa de Pós-Graduação em Ciência da Computação (UFERSA/UERN), concluída em 2026.

> Classificação e interpretação de padrões ópticos associados a índices de refração em imagens de sensores SPR por redes neurais convolucionais.

[Resultados](#resultados-principais) · [Experimentos](#experimentos) · [Como executar](#como-executar) · [Citação](#como-citar)

## Sobre a pesquisa

A pesquisa investiga o uso de redes neurais convolucionais (CNNs) e técnicas de aprendizado de máquina para distinguir pequenas variações do índice de refração a partir de padrões ópticos em imagens SPR, bem como interpretar as regiões e representações associadas às decisões dos modelos.

| Característica | Configuração |
|---|---|
| Classes de índice de refração | 1.33, 1.335, 1.34, 1.345 e 1.35 |
| Base simulada | 600 imagens (120 por classe) |
| Base sintética (GAN) | 600 imagens |
| Base combinada | 1.200 imagens |
| Entrada da CNN | 224 × 224 pixels, escala de cinza |
| Avaliação | Divisão estratificada 80/10/10 e validação cruzada estratificada (5 folds) |
| Teste experimental externo | 3 imagens, distintas dos dados de treinamento |

### Arquitetura e abordagem

```text
Imagem SPR (224 × 224 × 1)
    ↓
CNN personalizada: Conv(64) → Conv(128) → Conv(256) → Conv(512)
    ↓
Classificação em cinco índices de refração
```

Cada bloco convolucional utiliza max pooling. A arquitetura final emprega uma camada densa de 256 unidades, dropout de 0,5 e saída softmax com cinco classes. O autor confirmou a utilização da versão final da CNNv2, com treinamento de 20 épocas, nas análises SHAP, na extração de características para os classificadores tradicionais e na classificação dos feature maps. Os modelos treinados sobre as bases de mapas têm artefatos próprios. A comparação dos arquivos históricos por SHA-256 confirmou que a cópia da CNNv2 em FeaturesMAPS, Experimentonovo e AutoML é idêntica ao arquivo da CNNv2; o arquivo SHAP é um contêiner `.keras` diferente. Além da classificação, são avaliados os efeitos da segmentação por SAM (Segment Anything Model), os mapas médios de ativação e os métodos Grad-CAM e SHAP. A pesquisa também compara abordagens com k-NN, classificadores sobre características profundas e YOLOv8n-CLS.

## Resultados principais

### CNN: imagens completas versus máscaras SAM

A validação cruzada em cinco folds sobre a base simulada (600 imagens) foi conduzida com partições correspondentes para as duas condições.

| Condição | Acurácia média | F1-score ponderado médio |
|---|---:|---:|
| **Imagens completas** | **99,33%** | **99,33%** |
| Máscaras SAM | 93,67% | 93,61% |

| Imagens completas | Máscaras SAM |
|:---:|:---:|
| ![Matriz de confusão agregada da CNN com imagens completas](results/kfold/fold_sim/matriz_confusao_agregada_kfold5.png) | ![Matriz de confusão agregada da CNN com máscaras SAM](results/kfold/fold_sam/matriz_confusao_agregada_sam.png) |
| 596 de 600 imagens classificadas corretamente | 562 de 600 imagens classificadas corretamente |

As imagens completas apresentaram uma vantagem média de **5,67 pontos percentuais** na acurácia (p = 0,00742, teste t pareado complementar). Os quatro erros na condição de imagens completas ocorreram entre os índices 1.335 (real) e 1.33 (predito). A interpretação estatística requer cautela, pois os conjuntos de treinamento dos folds se sobrepõem.

[Métricas por fold — imagens completas](results/kfold/fold_sim/resultados_por_fold.csv) · [Métricas por fold — SAM](results/kfold/fold_sam/resultados_por_fold.csv) · [Comparação pareada](results/kfold/fold_sam/teste_t_pareado_original_vs_sam.csv)

### Experimento adicional: YOLOv8n-CLS

O YOLOv8n-CLS foi avaliado em um experimento separado, com 480 imagens de treino, 60 de validação e 60 de teste. O treinamento configurado para 50 épocas foi interrompido após 22 épocas. A acurácia no conjunto de teste foi **46,67%** e o F1 macro, **44,04%**. O protocolo é diferente do K-Fold da CNN; os valores não constituem uma comparação direta sob as mesmas partições.

[Matriz de confusão](results/yolo_cls/confusion_matrix_test.png) · [Relatório de classificação](results/yolo_cls/classification_report_test.txt) · [Curvas de treinamento](results/yolo_cls/results.png)

Os resultados acima são históricos e pertencem aos experimentos da dissertação, não a novos treinamentos realizados durante a organização deste repositório. A avaliação com apenas três imagens experimentais externas não é suficiente para concluir ampla generalização.

## Experimentos

Os 21 notebooks estão organizados por etapa de pesquisa. Os links abaixo levam às pastas correspondentes.

| Etapa | Conteúdo |
|---|---|
| [CNN](notebooks/01_cnn/) | Treinamento com imagens simuladas, GAN, combinadas e segmentadas |
| [Validação cruzada](notebooks/02_cross_validation/) | K-Fold estratificado e comparação com máscaras SAM nos mesmos folds |
| [Pré-processamento](notebooks/03_preprocessing/) | Segmentação por SAM |
| [Feature maps](notebooks/04_feature_maps/) | Modelos por camada, classificação com mapas médios e análise morfológica |
| [Explicabilidade](notebooks/05_explainability/) | Grad-CAM e SHAP |
| [Classificadores](notebooks/06_classifiers/) | Projeções k-NN e classificadores de características profundas |
| [YOLOv8n-CLS](notebooks/07_yolo_cls/) | Classificação de imagens SPR com YOLOv8 |

Outros diretórios:

- [data/](data/) — procedência e orientações para obter os dados autorizados, sem distribuir o dataset.
- [results/](results/) — matrizes, métricas e registros agregados dos experimentos.
- [docs/](docs/) — documentação de escopo, correspondência com os notebooks de origem e caminhos.
- [scripts/](scripts/) — verificação estrutural e extrator de mapas médios preparado após a conclusão da dissertação.
- [tests/](tests/) — testes unitários da média dos canais.

## Como executar

Ambiente documentado na dissertação: **Python 3.11.9, TensorFlow 2.16.1 e Keras 3.5.0**, em Windows/CPU. Utilize uma cópia independente do projeto.

```bash
git clone https://github.com/Mateusvll/spr-image-classification.git
cd spr-image-classification
```

### 1. Crie um ambiente Python 3.11 e instale as dependências

No Windows:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Selecione o interpretador `.venv` como kernel do notebook no Jupyter ou VS Code. Para os experimentos opcionais, consulte [requirements-sam.txt](requirements-sam.txt) e [requirements-yolo.txt](requirements-yolo.txt). SAM requer também o checkpoint correspondente; as versões originais dessas dependências adicionais ainda precisam ser confirmadas.

### 2. Organize os dados locais

Copie apenas os arquivos e pesos autorizados para `work/`, respeitando o [mapa de caminhos](docs/paths.csv). Essa pasta é ignorada pelo Git. Consulte [data/README.md](data/README.md) antes de executar os notebooks.

### 3. Execute as verificações disponíveis

Com o ambiente virtual ativo (ou usando seu interpretador diretamente):

```bash
python scripts/check_repository.py
python -m unittest discover -s tests -v
```

A checagem estrutural verifica o formato e a sintaxe dos notebooks; os quatro testes unitários usam NumPy e tensores sintéticos. Nenhum desses testes treina ou avalia os classificadores.

Para testar a extração média dos feature maps a partir de um modelo treinado autorizado, consulte [a rotina de reprodução](docs/feature_maps_verification.md).

## Reprodutibilidade e abrangência

- A organização ocorreu após a conclusão do mestrado: caminhos foram adaptados e os notebooks foram separados, sem novo treinamento.
- A sintaxe dos 21 notebooks (189 células de código) e quatro testes unitários da média dos canais foram verificados. Os treinamentos e inferências completos não foram reexecutados.
- A versão metodológica da CNN (CNNv2 final, 20 épocas) foi confirmada pelo autor para SHAP, classificadores de características profundas e classificação dos mapas. A comparação de checkpoints confirma a cópia idêntica usada como referência em AutoML, FeaturesMAPS e análise morfológica; o arquivo do SHAP tem SHA-256 diferente, sem comparação interna dos tensores de pesos.
- As 600 máscaras SAM usadas no K-Fold correspondem às da pasta CNNv2 em nome, tamanho e data; dez amostras de cinco classes têm SHA-256 idêntico. O notebook candidato usa bounding box vertical e SAM ViT-H. Os 2.400 mapas médios também correspondem aos da pasta FeaturesMAPS; oito pares de amostras têm SHA-256 idêntico. A geração histórica ainda não foi reexecutada: no caso dos mapas, é necessário verificar se a extração carregou os pesos treinados. Consulte [as evidências e limitações](docs/publication_review.md).
- O escopo se limita ao estudo de **cinco classes**; experimentos posteriores de interpolação não integram este repositório.

**Dados e autoria:** as imagens simuladas foram disponibilizadas por Sales (2024), as sintéticas são oriundas de Saraiva (2025) e as experimentais, dos estudos de Sales (2024) e Oliveira et al. (2025), conforme a dissertação. A contribuição desta pesquisa consiste na classificação e interpretação das imagens. Os datasets e pesos treinados não são distribuídos, e sua inclusão exige autorização dos responsáveis.

## Como citar

LOPES, Mateus Victor de Lira. *Classificação e interpretação de padrões ópticos associados a índices de refração em imagens de sensores SPR por redes neurais convolucionais*. Dissertação (Mestrado em Ciência da Computação) — UFERSA/UERN, 2026.

Os metadados do código estão disponíveis em [CITATION.cff](CITATION.cff), também reconhecido pelo recurso de citação do GitHub. Não foi definida uma licença de reutilização; tornar o repositório visível não equivale a conceder uma licença de código aberto.

## English summary

This repository accompanies a completed master's dissertation on SPR image-response classification and interpretation using CNNs. The study covers five refractive indices (1.33–1.35), simulated and GAN-generated images, cross-validation, SAM segmentation, feature maps, explainability, and machine-learning classifiers. Historical 5-fold mean accuracy was 99.33% for full simulated images and 93.67% for SAM-masked images. The notebooks are written in Portuguese. This curated repository includes historical aggregate results and structural checks, not a fully rerun reproduction; third-party datasets and trained models are not distributed.
