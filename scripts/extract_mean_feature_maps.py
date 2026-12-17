"""Reprodução posterior à dissertação, não o extrator histórico confirmado.

Gera um mapa médio por camada Conv2D e por imagem usando um modelo .keras
treinado fornecido pelo pesquisador. Por segurança, exige uma pasta de saída
nova e nunca altera os mapas históricos.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

CLASSES = ("1.33", "1.335", "1.34", "1.345", "1.35")
EXTENSIONS = {".png", ".jpg", ".jpeg"}


def mean_map(activation: np.ndarray) -> np.ndarray:
    """Calcula a média dos canais H × W × C, preservando a dimensão espacial."""
    activation = np.asarray(activation)
    if activation.ndim == 4 and activation.shape[0] == 1:
        activation = activation[0]
    if activation.ndim != 3 or activation.shape[-1] == 0:
        raise ValueError(f"Esperada ativação H × W × C: {activation.shape}")
    if not np.isfinite(activation).all():
        raise ValueError("Ativações não finitas.")
    return activation.mean(axis=-1)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def extract(model_path: Path, images: Path, output: Path, limit: int | None) -> None:
    if not model_path.is_file() or model_path.suffix.lower() != ".keras":
        raise ValueError("Informe um modelo treinado .keras existente.")
    if not images.is_dir():
        raise ValueError("Pasta de imagens não encontrada.")
    images, output = images.resolve(), output.resolve()
    if output == images or images in output.parents or output in images.parents:
        raise ValueError("A pasta de saída deve estar separada da pasta de imagens.")
    if output.exists():
        raise FileExistsError("A pasta de saída já existe: escolha uma pasta nova.")
    if limit is not None and limit <= 0:
        raise ValueError("--limit-per-class deve ser positivo.")

    import tensorflow as tf
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    groups: dict[str, list[Path]] = {}
    for label in CLASSES:
        folder = images / label
        if not folder.is_dir():
            raise ValueError(f"Classe ausente: {label}")
        files = sorted(p for p in folder.iterdir()
                       if p.is_file() and p.suffix.lower() in EXTENSIONS)
        if limit is not None:
            files = files[:limit]
        if not files:
            raise ValueError(f"Nenhuma imagem na classe {label}.")
        if len({p.stem.casefold() for p in files}) != len(files):
            raise ValueError(f"Nomes de imagens duplicados na classe {label}.")
        groups[label] = files

    model = tf.keras.models.load_model(model_path, compile=False)
    layers = [layer for layer in model.layers
              if isinstance(layer, tf.keras.layers.Conv2D)]
    if len(layers) != 4 or [layer.filters for layer in layers] != [64, 128, 256, 512]:
        raise ValueError("O modelo não corresponde à arquitetura CNN de quatro convoluções.")
    if tuple(model.input_shape[1:]) != (224, 224, 1):
        raise ValueError(f"Entrada incompatível: {model.input_shape}")
    intermediate = tf.keras.Model(inputs=model.inputs,
                                  outputs=[layer.output for layer in layers])
    output.mkdir(parents=True, exist_ok=False)
    count = 0
    for label, files in groups.items():
        for index in range(1, 5):
            (output / f"conv_{index}" / label).mkdir(parents=True, exist_ok=True)
        for path in files:
            img = tf.keras.utils.load_img(path, target_size=(224, 224),
                                         color_mode="grayscale", interpolation="nearest")
            array = tf.keras.utils.img_to_array(img)[None, ...] / 255.0
            activations = intermediate(array, training=False)
            for index, activation in enumerate(activations, 1):
                avg = mean_map(np.asarray(activation))
                destination = output / f"conv_{index}" / label / f"{path.stem}_mean.png"
                # Imita a representação de cor do extrator candidato histórico.
                fig, ax = plt.subplots(figsize=(5, 5))
                ax.imshow(avg, cmap="viridis")
                ax.axis("off")
                fig.savefig(destination, bbox_inches="tight", pad_inches=0)
                plt.close(fig)
                count += 1
    manifest = {
        "status": "reproducao_posterior_nao_comprovada_como_extracao_historica",
        "model_file": model_path.name,
        "model_sha256": sha256(model_path),
        "tensorflow": tf.__version__,
        "matplotlib": matplotlib.__version__,
        "numpy": np.__version__,
        "preprocessing": "grayscale 224x224 nearest; divide by 255",
        "aggregation": "mean of channels",
        "layers": [layer.name for layer in layers],
        "images_per_class": {label: len(files) for label, files in groups.items()},
        "maps_generated": count,
    }
    (output / "manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(f"{count} mapas salvos em {output}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", type=Path, required=True, help="Modelo treinado .keras")
    parser.add_argument("--images", type=Path, required=True, help="Base com pastas das 5 classes")
    parser.add_argument("--output", type=Path, required=True, help="Diretório novo")
    parser.add_argument("--limit-per-class", type=int, help="Limita imagens por classe para teste")
    args = parser.parse_args()
    extract(args.model, args.images, args.output, args.limit_per_class)


if __name__ == "__main__":
    main()
