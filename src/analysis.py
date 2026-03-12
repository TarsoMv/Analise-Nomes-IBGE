import pandas as pd
import matplotlib.pyplot as plt

df_final = pd.read_csv("data\data.csv")
print(df_final.info())

print(df_final.shape)

print(df_final.sort_values("frequencia", ascending=False).head(10))

#Primeiro gráfico: Rank 1 ao decorrer das decadas 

decada = 2000

df_decada = df_final[df_final["decada"] == decada]

df_decada = df_decada.sort_values("frequencia", ascending=False).head(10)

plt.figure(figsize=(10,6))

plt.bar(df_decada["nome"], df_decada["frequencia"])

plt.title(f"Top 10 nomes na década de {decada}")
plt.xlabel("Nome")
plt.ylabel("Frequência")

plt.xticks(rotation=45)

plt.show()

#

nome = "ANA"

df_nome = (
    df_final[df_final["nome"] == nome]
    .sort_values("decada")
)

plt.figure(figsize=(10,6))

plt.plot(
    df_nome["decada"],
    df_nome["frequencia"],
    marker="o"
)

plt.title(f"Evolução da popularidade do nome {nome}")
plt.xlabel("Década")
plt.ylabel("Frequência")

plt.grid(True)

plt.show()

##

df_group = df_final.groupby(["decada", "sexo"])["frequencia"].sum().reset_index()

df_group["porcentagem"] = (
    df_group.groupby("decada")["frequencia"]
    .transform(lambda x: x / x.sum() * 100)
)

df_pivot = df_group.pivot(
    index="decada",
    columns="sexo",
    values="porcentagem"
)

plt.figure(figsize=(10,6))

plt.plot(df_pivot.index, df_pivot["MASCULINO"], marker="o", label="Masculino")
plt.plot(df_pivot.index, df_pivot["FEMININO"], marker="o", label="Feminino")

plt.title("Distribuição Percentual de Nomes por Sexo ao Longo das Décadas")
plt.xlabel("Década")
plt.ylabel("Porcentagem (%)")

plt.legend()
plt.grid(True)

plt.show()
