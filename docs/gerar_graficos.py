"""Gráficos do projeto. O notebook usa estas funções; para salvar as imagens do README:
python docs/gerar_graficos.py
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
CSV = RAIZ / "volume-trafego-praca-pedagio-2025_mensal_consolidado.csv"
SAIDA = RAIZ / "docs"

AZUL, CINZA, TINTA, TINTA_SUAVE = "#2a78d6", "#b9b8b2", "#0b0b0b", "#52514e"
MESES = ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul", "Ago", "Set", "Out", "Nov", "Dez"]
ROTULOS = {"OCR/PLACA": "OCR / placa"}
FONTE = "Fonte: ANTT, 2025. Volume = passagens pelas praças de pedágio."


def br(valor: float, casas: int = 1) -> str:
    return f"{valor:.{casas}f}".replace(".", ",")


def carregar() -> pd.DataFrame:
    return pd.read_csv(CSV, sep=";", encoding="latin-1", decimal=",", thousands=".", low_memory=False)


def meses_por_concessionaria(df: pd.DataFrame) -> pd.Series:
    return df.groupby("concessionaria")["mes_ano"].nunique()


def _titulos(fig, titulo: str, subtitulo: str, nota: str = FONTE) -> None:
    altura = fig.get_figheight()
    fig.get_layout_engine().set(rect=(0, 0.5 / altura, 1, 1 - 1.35 / altura))  # reserva título e fonte
    fig.text(0.015, 1 - 0.14 / altura, titulo, va="top", fontsize=14, fontweight="bold", color=TINTA)
    fig.text(0.015, 1 - 0.48 / altura, subtitulo, va="top", fontsize=10.5, color=TINTA_SUAVE)
    fig.text(0.015, 0.1 / altura, nota, fontsize=8.5, color=TINTA_SUAVE)


def barras(volume: pd.Series, total: float, titulo: str, subtitulo: str,
           nota: str = FONTE, destaques: int = 1):
    """Barras horizontais ordenadas, com valor e participação em cada barra."""
    fig, ax = plt.subplots(figsize=(9, 0.44 * len(volume) + 1.5), layout="constrained")
    cores = [AZUL] * destaques + [CINZA] * (len(volume) - destaques)
    marcas = ax.barh([ROTULOS.get(i, i) for i in volume.index], volume / 1e6, color=cores, height=0.68)
    ax.bar_label(marcas, [f"{br(v / 1e6)} mi  ({br(v / total * 100)}%)" for v in volume],
                 padding=5, fontsize=10, color=TINTA)
    ax.invert_yaxis()
    ax.set_xlim(0, volume.max() / 1e6 * 1.28)
    ax.xaxis.set_visible(False)
    ax.tick_params(axis="y", length=0, labelsize=10)
    ax.spines[["top", "right", "bottom"]].set_visible(False)
    ax.spines["left"].set_color(CINZA)
    ax.grid(False)
    _titulos(fig, titulo, subtitulo, nota)
    return fig


def concessionarias(df: pd.DataFrame):
    volume = df.groupby("concessionaria")["volume_total"].sum().sort_values(ascending=False)
    top = volume.head(10)
    meses = meses_por_concessionaria(df)
    parciais = [nome for nome in top.index if meses[nome] < 12]
    top.index = [f"{nome} *" if nome in parciais else nome for nome in top.index]
    nota = FONTE + "".join(f"\n* {nome}: {meses[nome]} meses de dados." for nome in parciais)
    return barras(top, volume.sum(), "RIOSP lidera o volume de pedágio em 2025",
                  f"10 maiores de {len(volume)} concessionárias. As três primeiras somam "
                  f"{br(volume.head(3).sum() / volume.sum() * 100)}%.", nota, destaques=3)


def categoria(df: pd.DataFrame, coluna: str, titulo: str, subtitulo: str):
    volume = df.groupby(coluna)["volume_total"].sum().sort_values(ascending=False)
    return barras(volume, volume.sum(), titulo, subtitulo)


def cobranca(df: pd.DataFrame):
    return categoria(df, "tipo_cobranca", "A cobrança automática já é a mais usada",
                     "Passagens por tipo de cobrança")


def veiculos(df: pd.DataFrame):
    return categoria(df, "tipo_de_veiculo", "Veículos de passeio são a maior parte do fluxo",
                     "Passagens por tipo de veículo")


def mensal(df: pd.DataFrame):
    """Dois painéis: todas as concessionárias e apenas as que têm os 12 meses."""
    meses = meses_por_concessionaria(df)
    completas = meses[meses == 12].index
    bases = [
        (f"Todas as {len(meses)} concessionárias", df),
        (f"Base comparável: {len(completas)} com 12 meses de dados",
         df[df["concessionaria"].isin(completas)]),
    ]
    fig, eixos = plt.subplots(2, 1, figsize=(9, 6.4), layout="constrained")
    for ax, (nome, dados) in zip(eixos, bases):
        serie = dados.groupby("mes_ano")["volume_total"].sum().sort_index() / 1e6
        cores = [AZUL if v in (serie.max(), serie.min()) else CINZA for v in serie]
        marcas = ax.bar(MESES, serie, color=cores, width=0.68)
        ax.bar_label(marcas, [br(v) for v in serie], padding=3, fontsize=9, color=TINTA)
        ax.set_title(nome, loc="left", fontsize=10.5, color=TINTA)
        ax.set_ylim(0, serie.max() * 1.18)
        ax.yaxis.set_visible(False)
        ax.tick_params(axis="x", length=0)
        ax.spines[["top", "right", "left"]].set_visible(False)
        ax.spines["bottom"].set_color(CINZA)
        ax.grid(False)
    _titulos(fig, "O pico mensal muda quando a base é comparável",
             "Milhões de passagens por mês. Em azul, o maior e o menor mês de cada painel.")
    return fig


def cobranca_por_veiculo_tabela(df: pd.DataFrame) -> pd.DataFrame:
    """Participação (%) de cada tipo de cobrança dentro de cada tipo de veículo."""
    tabela = df.pivot_table(index="tipo_de_veiculo", columns="tipo_cobranca",
                            values="volume_total", aggfunc="sum", fill_value=0)
    tabela = tabela.div(tabela.sum(axis=1), axis=0) * 100
    ordem = tabela.sum(axis=0).index.tolist()
    automatica = next(c for c in ordem if c.startswith("Autom"))
    manual = next(c for c in ordem if c.startswith("Manual"))
    outras = [c for c in ordem if c not in (automatica, manual)]
    return tabela[[automatica, manual, *outras]].sort_values(automatica, ascending=False)


def cobranca_por_veiculo(df: pd.DataFrame):
    """Barras 100% empilhadas: como cada tipo de veículo paga o pedágio."""
    tabela = cobranca_por_veiculo_tabela(df)
    cores = [AZUL, CINZA, "#6f6e69"]
    fig, ax = plt.subplots(figsize=(9, 3.6), layout="constrained")
    base = pd.Series(0.0, index=tabela.index)
    for cor, coluna in zip(cores, tabela.columns):
        valores = tabela[coluna]
        ax.barh(tabela.index, valores, left=base, color=cor, height=0.62,
                edgecolor="white", linewidth=1.5, label=ROTULOS.get(coluna, coluna))
        for i, (v, inicio) in enumerate(zip(valores, base)):
            if v >= 8:
                ax.text(inicio + v / 2, i, f"{br(v, 2 if 99.9 < v < 100 else 1)}%", ha="center", va="center", fontsize=10,
                        color="white" if cor != CINZA else TINTA)
        base += valores
    ax.invert_yaxis()
    ax.set_xlim(0, 100)
    ax.xaxis.set_visible(False)
    ax.tick_params(axis="y", length=0, labelsize=10)
    ax.spines[["top", "right", "bottom", "left"]].set_visible(False)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 0.02), ncols=3, frameon=False, fontsize=9.5)
    _titulos(fig, "Veículos comerciais usam muito mais a cobrança automática",
             "Participação de cada tipo de cobrança nas passagens de cada tipo de veículo")
    return fig


def volume_por_praca_tabela(df: pd.DataFrame) -> pd.DataFrame:
    """Praças físicas e volume das concessionárias com 12 meses de dados.

    Os registros de free flow são excluídos: cada combinação de pórticos aparece como
    uma "praça" diferente, o que inflaria a contagem.
    """
    meses = meses_por_concessionaria(df)
    completas = meses[meses == 12].index
    free_flow = df["praca"].str.contains("free flow", case=False)
    base = df[df["concessionaria"].isin(completas) & ~free_flow]
    tabela = base.groupby("concessionaria").agg(pracas=("praca", "nunique"),
                                                volume=("volume_total", "sum"))
    tabela["volume_mi"] = tabela["volume"] / 1e6
    tabela["mi_por_praca"] = tabela["volume_mi"] / tabela["pracas"]
    return tabela[["pracas", "volume_mi", "mi_por_praca"]].sort_values("mi_por_praca", ascending=False)


def pracas(df: pd.DataFrame):
    """Dispersão entre número de praças físicas e volume anual."""
    tabela = volume_por_praca_tabela(df)
    mediana = tabela["mi_por_praca"].median()
    fig, ax = plt.subplots(figsize=(9, 5.6), layout="constrained")
    limite_x = tabela["pracas"].max() + 1
    limite_y = tabela["volume_mi"].max() * 1.12
    ax.plot([0, limite_x], [0, mediana * limite_x], color=CINZA, linewidth=1.2, linestyle="--")
    ax.text(limite_x, mediana * limite_x + 1.5, f"mediana: {br(mediana)} mi por praça",
            ha="right", va="bottom", fontsize=9, color=TINTA_SUAVE)
    acima = tabela["mi_por_praca"] > mediana
    ax.scatter(tabela.loc[acima, "pracas"], tabela.loc[acima, "volume_mi"], s=64, color=AZUL,
               edgecolor="white", label="acima da mediana", zorder=3)
    ax.scatter(tabela.loc[~acima, "pracas"], tabela.loc[~acima, "volume_mi"], s=64, color=CINZA,
               edgecolor="white", label="na mediana ou abaixo", zorder=3)
    for nome in ["ECOVIAS PONTE", "AUTOPISTA LITORAL SUL", "RIOSP", "VIA SUL", "VIA BRASIL"]:
        if nome in tabela.index:
            linha = tabela.loc[nome]
            esquerda = nome == "RIOSP"
            ax.annotate(nome.title().replace("Riosp", "RIOSP"), (linha["pracas"], linha["volume_mi"]),
                        xytext=(-8 if esquerda else 8, 0), textcoords="offset points",
                        ha="right" if esquerda else "left", va="center", fontsize=9, color=TINTA)
    ax.set_xlim(0, limite_x)
    ax.set_ylim(0, limite_y)
    ax.set_xlabel("Praças físicas", color=TINTA_SUAVE)
    ax.set_ylabel("Milhões de passagens em 2025", color=TINTA_SUAVE)
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(CINZA)
    ax.tick_params(length=0)
    ax.legend(loc="upper left", frameon=False, fontsize=9.5)
    correlacao = tabela["pracas"].corr(tabela["volume_mi"])
    _titulos(fig, "Ter mais praças não garante mais tráfego",
             f"{len(tabela)} concessionárias com 12 meses de dados. Correlação de {br(correlacao, 2)}.",
             FONTE + "\nRegistros de free flow excluídos.")
    return fig


def main() -> None:
    plt.switch_backend("Agg")
    df = carregar()
    for nome, funcao in [("top_concessionarias", concessionarias), ("tipo_cobranca", cobranca),
                         ("tipo_veiculo", veiculos), ("volume_mensal", mensal),
                         ("cobranca_por_veiculo", cobranca_por_veiculo), ("volume_por_praca", pracas)]:
        fig = funcao(df)
        fig.savefig(SAIDA / f"{nome}.png", dpi=170, facecolor="white")
        plt.close(fig)


if __name__ == "__main__":
    main()
