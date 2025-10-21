# test_module.py

import unittest
from medical_data_visualizer import draw_cat_plot, draw_heat_map
import matplotlib.pyplot as plt

class TestMedicalDataVisualizer(unittest.TestCase):

    def test_draw_cat_plot(self):
        """Prueba que draw_cat_plot devuelve un objeto Seaborn Catplot"""
        fig = draw_cat_plot()
        # Verificamos que sea un objeto Seaborn (FacetGrid)
        self.assertEqual(fig.__class__.__name__, "FacetGrid")
        # Cerramos la figura para no sobrecargar la memoria
        plt.close(fig.fig)

    def test_draw_heat_map(self):
        """Prueba que draw_heat_map devuelve un objeto Matplotlib Figure"""
        fig = draw_heat_map()
        self.assertEqual(fig.__class__.__name__, "Figure")
        # Cerramos la figura para no sobrecargar la memoria
        plt.close(fig)

if __name__ == "__main__":
    unittest.main()
