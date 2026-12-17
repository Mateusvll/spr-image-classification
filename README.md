# SPR Image Classification

**Classificação e interpretação de padrões ópticos associados a índices de refração em imagens de sensores SPR por redes neurais convolucionais**

Mateus Victor de Lira Lopes — Mestrado em Ciência da Computação, UFERSA/UERN, 2026.

Research code accompanying a completed MSc dissertation on surface plasmon resonance (SPR) image classification using convolutional neural networks. The notebooks are in Portuguese. The repository includes historical aggregate results, but does not distribute third-party datasets or trained models.

## Objetivo

Investigar se uma CNN personalizada distingue pequenas variações do índice de refração em imagens SPR e analisar as representações e regiões que fundamentam suas decisões.

## Metodologia

Cinco classes (1.33, 1.335, 1.34, 1.345 e 1.35), imagens em escala de cinza de 224 × 224, bases de 600 simuladas, 600 GAN e 1.200 combinadas. Particionamento 80/10/10 estratificado, validação cruzada em cinco folds, comparação com máscaras SAM, mapas de características, Grad-CAM, SHAP, projeções k-NN, classificadores com deep features e YOLOv8n-CLS. Três imagens experimentais externas foram empregadas após o treinamento.

## Resultados históricos

| Validação cruzada | Acurácia média |
|---|---:|
| CNN (imagens completas) | 99,33% |
| CNN (máscaras SAM) | 93,67% |

No experimento separado de YOLOv8n-CLS (divisão 80/10/10), a acurácia nas 60 imagens de teste foi 46,67% e o F1 macro foi 44,04%. O protocolo difere da validação cruzada da CNN. Consulte os registros originais em `results/yolo_cls/`.

Diferença: 5,67 pontos percentuais (p = 0,00742, teste t pareado complementar). Matrizes e CSVs originais em `results/kfold/`. A disponibilidade de apenas três imagens experimentais limita as conclusões sobre generalização.

## Estrutura

- `notebooks/01_cnn/`
- `notebooks/02_cross_validation/`
- `notebooks/03_preprocessing/`
- `notebooks/04_feature_maps/`
- `notebooks/05_explainability/`
- `notebooks/06_classifiers/`
- `notebooks/07_yolo_cls/`
- `data/`: procedência e informações para obter dados autorizados (sem dataset).
- `results/`: resultados agregados originais, sem modelos.
- `docs/`: escopo, rastreabilidade de código, caminhos e verificações de execução.
- `scripts/`: verificação estrutural e extrator de mapas médios preparado após a defesa.
- `tests/`: testes unitários da média dos canais.
- `CITATION.cff`: informações para citação do código.
- `work/`: área de trabalho local, ignorada pelo Git.

## Preparação do ambiente

A dissertação documenta Python 3.11.9, TensorFlow 2.16.1 e Keras 3.5.0 em Windows/CPU. Em uma cópia separada: crie um ambiente Python 3.11, instale `requirements.txt` e selecione o kernel no VS Code/Jupyter. YOLO exige `requirements-yolo.txt`; SAM exige dependências adicionais e checkpoint; confirme as versões no ambiente original. Depois copie as bases e modelos autorizados na estrutura descrita em `docs/paths.csv`, dentro de `work/`. Execute os notebooks em ordem lógica e compare as saídas com os arquivos históricos.

### Verificação rápida

A partir da raiz do projeto:

```bash
python scripts/check_repository.py
python -m unittest discover -s tests -v
```

A primeira verificação usa apenas a biblioteca padrão do Python. A segunda requer NumPy e testa a agregação dos feature maps com tensores sintéticos. Nenhuma delas treina ou avalia os classificadores.

Veja [como reproduzir a extração de mapas médios](docs/feature_maps_verification.md) com os pesos treinados autorizados, sem substituir os resultados históricos.

## Status

**Código organizado referente à dissertação concluída.** Esta organização é posterior e não pretende alterar as evidências científicas. A lógica foi preservada, com adaptações nos caminhos e subdivisão de células; não houve novo treinamento. Há verificações de procedência e execução pendentes, especialmente a procedência da extração dos mapas. O notebook original do YOLOv8n-CLS foi localizado e adaptado, sem reexecução. A verificação estrutural de 21 notebooks e 189 células de código passou, assim como quatro testes unitários da média dos canais. Os treinamentos e as inferências completas não foram reexecutados. Consulte [as limitações de reprodutibilidade](docs/publication_review.md). A pesquisa de interpolação de 23 classes foi excluída.

## Dados e autoria

As bases simulada e sintética foram disponibilizadas por outros pesquisadores (Sales, 2024; Saraiva, 2025, conforme dissertação); a pesquisa desenvolveu e avaliou a classificação. Não se atribui a este repositório a geração original das bases. Para incluir dados, pesos ou licença, confirmar autorização com os responsáveis.

## Como citar

LOPES, Mateus Victor de Lira. *Classificação e interpretação de padrões ópticos associados a índices de refração em imagens de sensores SPR por redes neurais convolucionais*. Dissertação (Mestrado em Ciência da Computação) — UFERSA/UERN, 2026.

O arquivo [CITATION.cff](CITATION.cff) contém os metadados do código. Não foi escolhida uma licença de reutilização; a disponibilização do repositório, por si só, não concede uma licença de código aberto.
