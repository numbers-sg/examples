# Numbers.sg examples: Singapore SORA, T-bills and COE in Python, Sheets and curl

Short, runnable examples using [Numbers.sg open data](https://github.com/numbers-sg/data): Singapore interest rates, T-bill auctions, COE results and more, read from the agency that publishes them and free to use under CC BY 4.0.

## Notebooks

Each one reads the CSV straight from [numbers-sg/data](https://github.com/numbers-sg/data), so it runs anywhere with pandas and matplotlib, no download or key.

| Notebook | What it shows | Open in Colab |
|---|---|---|
| [SORA since 2005](notebooks/sora.ipynb) | Daily SORA and 3-month Compounded SORA, yearly averages | [Colab](https://colab.research.google.com/github/numbers-sg/examples/blob/main/notebooks/sora.ipynb) |
| [T-bill yields since 1987](notebooks/tbill-auctions.ipynb) | Cut-off yield for every 6-month and 1-year auction, bid-to-cover | [Colab](https://colab.research.google.com/github/numbers-sg/examples/blob/main/notebooks/tbill-auctions.ipynb) |
| [COE premiums since 2010](notebooks/coe-results.ipynb) | Premium by category every round, bids per COE | [Colab](https://colab.research.google.com/github/numbers-sg/examples/blob/main/notebooks/coe-results.ipynb) |

The same notebooks run on Kaggle against the dataset copies there: [SORA](https://www.kaggle.com/code/greencalculus/singapore-sora-since-2005-first-look), [T-bills](https://www.kaggle.com/code/greencalculus/singapore-t-bill-yields-since-1987-first-look), [COE](https://www.kaggle.com/code/greencalculus/singapore-coe-premiums-since-2010-first-look).

## Google Sheets

Paste into a cell. The table refreshes itself.

```
=IMPORTDATA("https://numbers.sg/api/v1/tbill-auctions.csv")
=IMPORTDATA("https://numbers.sg/api/v1/sora.csv")
=IMPORTDATA("https://numbers.sg/api/v1/coe-results.csv")
```

## curl and the API

The free [Numbers.sg API](https://numbers.sg/developers/) needs no key. Every answer says when the source was last read.

```bash
curl -s https://numbers.sg/api/v1/                 # every dataset
curl -s https://numbers.sg/api/v1/tbill-auctions   # newest rows, as JSON
curl -s https://numbers.sg/api/v1/sora.csv         # every row, as CSV
```

## Python, one line

```python
import pandas as pd
tbills = pd.read_csv("https://raw.githubusercontent.com/numbers-sg/data/main/datasets/tbill-auctions/tbill-auctions.csv")
```

## AI agents

- **LangChain:** [`langchain-numbers-sg`](https://numbers.sg/developers/langchain/), eight tested tools (`pip install -U langchain-numbers-sg`).
- **Haystack:** [`haystack/`](haystack/) connects a Haystack agent to the same eight tools through the MCP server, tested every week.
- **Any MCP client** (Claude, Cursor and others): `https://numbers.sg/api/mcp`, no key.

## Credit

Data: [Numbers.sg](https://numbers.sg/), CC BY 4.0, with the publisher named in each dataset's README (for example, "Source: Monetary Authority of Singapore, compiled by Numbers.sg"). Cite the archive: [doi.org/10.5281/zenodo.24576628](https://doi.org/10.5281/zenodo.24576628).

The code in this repository is MIT-licensed: copy it freely.
