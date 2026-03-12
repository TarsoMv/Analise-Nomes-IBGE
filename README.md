# Análise de Nomes no Brasil

Projeto de análise de dados utilizando a API do IBGE para explorar a popularidade de nomes no Brasil ao longo das décadas.

## Tecnologias utilizadas

- Python
- Pandas
- Matplotlib
- API IBGE

## Pipeline do projeto

1. Coleta de dados via API
2. Limpeza e tratamento
3. Análise exploratória
4. Visualização de dados

## Análises

- Top 10 nomes por década
- Evolução da popularidade de nomes
- Distribuição de nomes por sexo

## Fonte dos dados

https://servicodados.ibge.gov.br/api/docs/nomes

## Como executar

```bash
pip install -r requirements.txt
python src/extract_api.py
python src/transform_data.py
python src/analysis.py
```

## Google Colab 

https://colab.research.google.com/drive/1_guK5ecks6Ppa8dMW4FmOX-i5MTsUvaY?usp=sharing
