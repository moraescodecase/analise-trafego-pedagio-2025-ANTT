"""Gera os gráficos do README a partir do CSV. Uso: python docs/gerar_graficos.py"""

import csv
from collections import Counter
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

RAIZ = Path(__file__).resolve().parent.parent
CSV = RAIZ / "volume-trafego-praca-pedagio-2025_mensal_consolidado.csv"
SAIDA = RAIZ / "docs"
AZUL, DESTAQUE = "#1f4e79", "#e07b00"
MESES = ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul", "Ago", "Set", "Out", "Nov", "Dez"]


def somar() -> dict[str, Counter]:
    colunas = ("concessionaria", "tipo_cobranca", "tipo_de_veiculo", "mes_ano")
    totais = {coluna: Counter() for coluna in colunas}
    with CSV.open(encoding="latin-1", newline="") as arquivo:
        for linha in csv.DictReader(arquivo, delimiter=";"):
            volume = float(linha["volume_total"].replace(".", "").replace(",", "."))
            for coluna in colunas:
                totais[coluna][linha[coluna]] += volume
    return totais


def numero(valor: float, casas: int = 1) -> str:
    return f"{valor:.{casas}f}".replace(".", ",")


def salvar(figura, eixo, titulo: str, nome: str) -> None:
    eixo.set_title(titulo, loc="left", fontsize=13, fontweight="bold", pad=12)
    eixo.spines[["top", "right"]].set_visible(False)
    figura.savefig(SAIDA / nome, dpi=150, facecolor="white")
    plt.close(figura)


def barras_horizontais(dados: list[tuple[str, float]], total: float, titulo: str, nome: str) -> None:
    rotulos, valores = zip(*reversed(dados))
    figura, eixo = plt.subplots(figsize=(9, 0.42 * len(dados) + 1.6), layout="constrained")
    cores = [AZUL] * (len(dados) - 1) + [DESTAQUE]
    barras = eixo.barh(rotulos, [v / 1e6 for v in valores], color=cores)
    eixo.bar_label(barras, [f"{numero(v / 1e6)} mi ({numero(v / total * 100)}%)" for v in valores], padding=4)
    eixo.set_xlim(0, max(valores) / 1e6 * 1.3)
    eixo.set_xlabel("Milhões de veículos")
    salvar(figura, eixo, titulo, nome)


def evolucao_mensal(meses: Counter) -> None:
    valores = [meses[f"{m:02d}/2025"] / 1e6 for m in range(1, 13)]
    figura, eixo = plt.subplots(figsize=(9, 4), layout="constrained")
    barras = eixo.bar(MESES, valores, color=[DESTAQUE if v == max(valores) else AZUL for v in valores])
    eixo.bar_label(barras, [numero(v) for v in valores], padding=3, fontsize=9)
    eixo.set_ylim(0, max(valores) * 1.15)
    eixo.set_ylabel("Milhões de veículos")
    salvar(figura, eixo, "Volume mensal em 2025", "volume_mensal.png")


def main() -> None:
    totais = somar()
    total = sum(totais["concessionaria"].values())
    barras_horizontais(totais["concessionaria"].most_common(10), total,
                       "10 concessionárias com maior volume", "top_concessionarias.png")
    barras_horizontais(totais["tipo_cobranca"].most_common(), total,
                       "Volume por tipo de cobrança", "tipo_cobranca.png")
    barras_horizontais(totais["tipo_de_veiculo"].most_common(), total,
                       "Volume por tipo de veículo", "tipo_veiculo.png")
    evolucao_mensal(totais["mes_ano"])


if __name__ == "__main__":
    main()
