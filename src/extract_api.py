import requests
import pandas as pd

decadas = [1950, 1960, 1970, 1980, 1990, 2000, 2010]

url_base = "https://servicodados.ibge.gov.br/api/v2/censos/nomes/ranking?decada="
headers = {'User-Agente':'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

dfs = []

for decada in decadas:
    url_decada = url_base + str(decada)
    
    response = requests.get(url_decada, headers=headers)

    if response.status_code != 200:
        print(f"Erro na década {decada}")
        continue


    data = response.json()
    
    df = pd.json_normalize(
        data,
        record_path="res",
        meta=["sexo", "localidade"]
    )
    
    df["decada"] = decada   # adiciona a década em cada linha
    
    dfs.append(df)

df_final = pd.concat(dfs, ignore_index=True)

df_final.to_csv("data\data.csv", index=False)