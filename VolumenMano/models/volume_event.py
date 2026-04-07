from datetime import datetime

class VolumeEvent:
    def __init__(self, prev_vol: float, new_vol: float, finger_distance: float):
        self.timestamp = datetime.now()
        self.prev_vol = prev_vol
        self.new_vol = new_vol
        self.distance = finger_distance

    def to_dict(self):
        """Convierte el objeto a diccionario para MongoDB"""
        return {
            "timestamp": self.timestamp,
            "previous_volume": round(self.prev_vol, 2),
            "new_volume": round(self.new_vol, 2),
            "finger_distance": round(self.distance, 2)
        }