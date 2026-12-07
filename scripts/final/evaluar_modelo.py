"""Calcula las métricas de validación y prueba con el archivo Keras guardado."""
import argparse
import json

import numpy as np
import pandas as pd
from sklearn.metrics import confusion_matrix, precision_recall_fscore_support
from tensorflow.keras.models import load_model

from caracteristicas import CLASES, NOMBRES
from diagnostico import Diagnostico
from rondas import ROOT


def evaluar(tabla, conjunto, red, contrato):
    filas = tabla.loc[tabla.conjunto == conjunto]
    caracteristicas = filas.loc[:, list(NOMBRES)].to_numpy()
    clases = np.asarray(CLASES)
    reales = np.array([CLASES.index(clase) for clase in filas.clase])
    x = ((caracteristicas - contrato.media) / contrato.escala).astype(np.float32)
    probabilidades = red(x, training=False).numpy()
    predichas = probabilidades.argmax(axis=1)
    matriz = confusion_matrix(reales, predichas, labels=np.arange(len(clases)))
    precision, recall, _, soporte = precision_recall_fscore_support(
        reales, predichas, labels=np.arange(len(clases)), zero_division=0,
    )
    probabilidades_reales = probabilidades[np.arange(len(reales)), reales]
    return {
        "ventanas": len(reales),
        "aciertos": int(np.count_nonzero(reales == predichas)),
        "exactitud": float(np.mean(reales == predichas)),
        "perdida": float(-np.log(np.clip(probabilidades_reales, 1e-7, 1)).mean()),
        "matriz": matriz.tolist(),
        "clases": {
            nombre: {"precision": float(p), "recall": float(r), "soporte": int(s)}
            for nombre, p, r, s in zip(clases, precision, recall, soporte)
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--resumen", action="store_true", help="Muestra model.summary().")
    parser.add_argument("--conjunto", choices=("val", "test", "ambos"), default="ambos")
    parser.add_argument("--json", action="store_true", help="Emite métricas en JSON.")
    args = parser.parse_args()
    if args.json and args.resumen:
        parser.error("usa --json o --resumen por separado")

    red = load_model(ROOT / "modelos/diagnostico.keras", compile=False)
    contrato = Diagnostico(ROOT / "modelos/diagnostico.npz")
    tabla = pd.read_csv(ROOT / "datos/final/caracteristicas.csv")
    if args.resumen:
        red.summary(line_length=70)
    conjuntos = ("val", "test") if args.conjunto == "ambos" else (args.conjunto,)
    resultados = {clave: evaluar(tabla, clave, red, contrato) for clave in conjuntos}
    if args.json:
        print(json.dumps(resultados, indent=2))
        return

    for clave, m in resultados.items():
        etiqueta = "Validación" if clave == "val" else "Prueba"
        print(f"\n{etiqueta}  {m['aciertos']}/{m['ventanas']}  |  "
              f"Exactitud {100*m['exactitud']:.2f} %  |  Pérdida {m['perdida']:.5f}")
        print("Clase           Precisión  Recall  Soporte")
        for clase, c in m["clases"].items():
            print(f"{clase:<15} {c['precision']:>8.3f}  {c['recall']:>6.3f}  {c['soporte']:>7}")
        print("Matriz (filas: real; columnas: predicción)")
        for fila in m["matriz"]:
            print(" ".join(f"{val:>4}" for val in fila))


if __name__ == "__main__":
    main()
