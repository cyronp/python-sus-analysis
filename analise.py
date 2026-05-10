import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import random

plt.style.use('_mpl-gallery')

state_mapping = {11: "Rondônia", 12: "Acre", 13: "Amazonas", 14: "Roraima", 15: "Pará", 16: "Amapá", 17: "Tocantins", 21: "Maranhão",
                22: "Piaui", 23: "Ceará", 24: "Rio Grande do Norte", 25: "Paraiba", 26: "Pernambuco", 27: "Alagoas", 28: "Sergipe", 
                29: "Bahia", 31: "Minas Gerais", 32: "Espirito Santo", 33: "Rio de Janeiro", 35: "São Paulo", 41: "Paraná", 42: "Santa Catarina",
                43: "Rio grande do Sul", 50: "Mato Grosso do Sul", 51: "Mato Grosso", 52: "Goiás", 53: "Distrito Federal" }

df = pd.read_csv('DENGBR26.csv', sep=',', low_memory=False)

quantidadeDeUnidades = df["SG_UF_NOT"].map(state_mapping).value_counts().reset_index().rename(columns={"index": 'Value', 'SG_UF_NOT': "Estados"})

colors = [(random.random(), random.random(), random.random()) for _ in range(len(quantidadeDeUnidades["Estados"]))]

fig, ax = plt.subplots()

y = quantidadeDeUnidades["count"].values
x = quantidadeDeUnidades["Estados"].values

ax.barh(x,y, color=colors)

plt.show()