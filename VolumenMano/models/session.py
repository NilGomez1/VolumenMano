from datetime import datetime


class Session:
    def __init__(self, start_time: datetime, end_time: datetime = None):
        self.start_time = start_time
        self.end_time = end_time
        self.duration = 0

    def to_dict(self):
        """Convierte el objeto a diccionario para MongoDB"""
        if self.end_time:
            self.duration = (self.end_time - self.start_time).total_seconds()

        return {
            "session_start": self.start_time,
            "session_end": self.end_time,
            "duration_seconds": self.duration
        }