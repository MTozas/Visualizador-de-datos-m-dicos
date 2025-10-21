# medical_data_visualizer.py

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# 1. Importar los datos
df = pd.read_csv("medical_examination.csv")

# 2. Agregar columna 'overweight'
# BMI = weight(kg) / (height(m))^2
df['overweight'] = (df['weight'] / ((df['height']/100) ** 2) > 25).astype(int)

# 3. Normalizar datos
# Para 'cholesterol' y 'gluc', 1 = bueno (0), >1 = malo (1)
df['cholesterol'] = (df['cholesterol'] > 1).astype(int)
df['gluc'] = (df['gluc'] > 1).astype(int)

def draw_cat_plot():
    # 4. Crear DataFrame para catplot usando melt
    df_cat = pd.melt(
        df,
        id_vars=['cardio'],
        value_vars=['cholesterol', 'gluc', 'smoke', 'alco', 'active', 'overweight']
    )

    # 5. Agrupar y contar valores por 'cardio'
    df_cat = df_cat.groupby(['cardio', 'variable', 'value']) \
                   .size() \
                   .reset_index(name='total')

    # 6. Crear gráfico de gatos
    fig = sns.catplot(
        data=df_cat,
        x='variable',
        y='total',
        hue='value',
        col='cardio',
        kind='bar'
    )

    fig.fig.suptitle("Categorical Plot")  # Título opcional
    return fig

def draw_heat_map():
    # 7. Limpieza de datos
    df_heat = df[
        (df['ap_lo'] <= df['ap_hi']) &
        (df['height'] >= df['height'].quantile(0.025)) &
        (df['height'] <= df['height'].quantile(0.975)) &
        (df['weight'] >= df['weight'].quantile(0.025)) &
        (df['weight'] <= df['weight'].quantile(0.975))
    ]

    # 8. Calcular matriz de correlación
    corr = df_heat.corr()

    # 9. Generar máscara para el triángulo superior
    mask = np.triu(np.ones_like(corr, dtype=bool))

    # 10. Configurar figura
    fig, ax = plt.subplots(figsize=(12, 10))

    # 11. Dibujar heatmap
    sns.heatmap(
        corr,
        mask=mask,
        annot=True,
        fmt=".1f",
        linewidths=.5,
        square=True,
        cmap="coolwarm",
        cbar_kws={"shrink": 0.5},
        ax=ax
    )

    fig.suptitle("Correlation Heatmap")  # Título opcional
    return fig
