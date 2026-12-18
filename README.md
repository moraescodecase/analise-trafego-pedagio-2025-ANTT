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
- Cada tipo de veículo paga do mesmo jeito?
- Ter mais praças significa ter mais tráfego?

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

No total, **julho** teve o maior volume (77,0 milhões) e **junho**, o menor (65,7 milhões). Mas 11 das 33 concessionárias não têm os 12 meses. Nas 22 com o ano completo, o maior volume é o de **janeiro** (65,5 milhões) e o menor, o de **fevereiro** (55,1 milhões).

![Volume mensal em 2025](docs/volume_mensal.png)

### Cobrança por tipo de veículo

**83,2%** das passagens de veículos comerciais usam cobrança automática, contra **51,5%** nos veículos de passeio.

![Cobrança por tipo de veículo](docs/cobranca_por_veiculo.png)

### Volume por praça

Entre as 22 concessionárias com o ano completo, a relação entre número de praças físicas e volume é fraca (correlação de 0,35). A **Ecovias Ponte**, com uma única praça, registra mais de 7 vezes o volume por praça da concessionária mediana.

![Praças físicas e volume](docs/volume_por_praca.png)

## Etapas da análise

```mermaid
flowchart LR
    A[CSV da ANTT] --> B[Carga com<br/>tratamento de erros]
    B --> C[Validação<br/>e qualidade]
    C --> D[6 análises<br/>com gráficos]
    D --> E[Conclusões e<br/>limitações]
```

A análise detalhada está no [notebook](analise_trafego_pedagio_2025.ipynb).

## Dados

Arquivo `volume-trafego-praca-pedagio-2025_mensal_consolidado.csv`, separador `;` e codificação Latin-1. A origem é a ANTT, Agência Nacional de Transportes Terrestres ([conjunto de dados no portal de dados abertos](https://dados.antt.gov.br/dataset/volume-trafego-praca-pedagio)).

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
pip install -r requirements.txt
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
