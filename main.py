import pandas as pd

dados = {
    "Nome": ["Jake Peralta", "Amy Santiago", "Charles Boyle"],
    "CPF": ["123.123.123-12", "345.345.345-45", "567.567.567-67"],
    "Status": ["Pendente", "Regular","Regular"],
}

df = pd.DataFrame(dados)
#print(df)

pendencias = df.loc[df["Status"]=="Pendente"]
print(pendencias)

# Exportar para Excel
pendencias.to_excel("pendencias.xlsx", index=False)