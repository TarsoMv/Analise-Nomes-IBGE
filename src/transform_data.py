import pandas as pd

df_final = pd.read_csv("data\data.csv")

df_final["sexo"] = "MASCULINO"

df_final.loc[df_final["nome"].str.lower().str.endswith(("a","as")), "sexo"] = "FEMININO"

df_final.to_csv("data\data.csv", index=False)