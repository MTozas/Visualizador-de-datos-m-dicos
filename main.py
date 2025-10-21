# main.py
from medical_data_visualizer import draw_cat_plot, draw_heat_map
import pandas as pd

# main.py
from medical_data_visualizer import draw_cat_plot, draw_heat_map

# Generar el gráfico categórico
cat_fig = draw_cat_plot()
cat_fig.savefig("catplot.png")

# Generar el mapa de calor
heat_fig = draw_heat_map()
heat_fig.savefig("heatmap.png")

print("Gráficos generados: catplot.png y heatmap.png")
