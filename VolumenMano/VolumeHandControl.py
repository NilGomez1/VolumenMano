import numpy as np


class VolumeController:
    def __init__(self, min_vol, max_vol):
        self.min_vol = min_vol
        self.max_vol = max_vol

    def calculate_volume(self, distance):
        """Mapea la distancia de los dedos (50-300px) al rango de Vol (min-max)"""
        # Ajusta los valores 50 y 300 según el tamaño de tu mano frente a la cámara
        vol = np.interp(distance, [50, 250], [self.min_vol, self.max_vol])

        # También calculamos un porcentaje visual para la barra (0-100%)
        vol_bar = np.interp(distance, [50, 250], [400, 150])
        vol_per = np.interp(distance, [50, 250], [0, 100])

        return vol, vol_bar, vol_per