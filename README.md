# Análise de tráfego nos pedágios de rodovias federais (ANTT, 2025)

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-an%C3%A1lise-150458?logo=pandas&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-notebook-F37626?logo=jupyter&logoColor=white)
![Licença](https://img.shields.io/badge/licen%C3%A7a-GPL--3.0-blue)

Análise exploratória do volume de veículos nas praças de pedágio das concessionárias de rodovias federais ao longo de 2025.

| 866,5 milhões | 33 | 142.820 | 12 |
|:---:|:---:|:---:|:---:|
| passagens de veículos | concessionárias | registros analisados | meses |

## Perguntas respondidas

- Quais concessionárias concentram o maior volume de veículos?
- Qual é a participação de cada tipo de cobrança?
- Que tipos de veículo mais circulam e como o volume varia no ano?

## Principais resultados

### Concessionárias

A **RIOSP** responde por 12,2% de todo o volume, e as três maiores somam cerca de 29%.

![10 concessionárias com maior volume](docs/top_concessionarias.png)

### Tipo de cobrança

A cobrança **automática** já representa 61% das passagens.

![Volume por tipo de cobrança](docs/tipo_cobranca.png)

### Tipo de veículo

Veículos de **passeio** são 64,8% do volume, e os comerciais, 33,2%.

![Volume por tipo de veículo](docs/tipo_veiculo.png)

### Evolução mensal

**Julho** teve o maior volume (77,0 milhões) e **junho**, o menor (65,7 milhões).

![Volume mensal em 2025](docs/volume_mensal.png)

## Etapas da análise

```mermaid
flowchart LR
    A[CSV da ANTT] --> B[Carregamento<br/>com tratamento de erros]
    B --> C[Validação<br/>de colunas]
    C --> D[Qualidade<br/>e duplicatas]
    D --> E[Granularidade]
    E --> F[Tratamento<br/>de datas]
    F --> G[Visualização]
```

A análise detalhada está no [notebook](analise_trafego_pedagio_2025.ipynb).

## Dados

Arquivo `volume-trafego-praca-pedagio-2025_mensal_consolidado.csv`, separador `;` e codificação Latin-1. A origem é a ANTT, Agência Nacional de Transportes Terrestres ([portal de dados abertos](https://dados.antt.gov.br)).

| Coluna | Descrição |
|---|---|
| `concessionaria` | Empresa que administra a rodovia |
| `mes_ano` | Mês de referência (`MM/AAAA`) |
| `sentido` | Sentido do tráfego |
| `praca` | Praça de pedágio |
| `tipo_cobranca` | Automática, manual ou OCR/placa |
| `categoria_eixo` | Categoria por número de eixos |
| `tipo_de_veiculo` | Passeio, comercial ou moto |
| `volume_total` | Quantidade de veículos |

## Como executar

Requer Python 3.11 ou superior.

```bash
git clone https://github.com/moraescodecase/analise-trafego-pedagio-2025-ANTT.git
cd analise-trafego-pedagio-2025-ANTT
python -m venv .venv
.venv\Scripts\activate          # no Linux/macOS: source .venv/bin/activate
pip install pandas matplotlib seaborn jupyter
jupyter notebook analise_trafego_pedagio_2025.ipynb
```

Para gerar novamente os gráficos desta página:

```bash
python docs/gerar_graficos.py
```

## Outros projetos

- [Data Warehouse e BI de vendas (SSIS, SSAS e SSRS)](https://github.com/moraescodecase/ETL_AdventureWorks_DW)

## Licença

Distribuído sob a [GPL-3.0](LICENSE).

## Autor

João Paulo Moraes, [@moraescodecase](https://github.com/moraescodecase)
