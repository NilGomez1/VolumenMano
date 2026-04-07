import cv2
import numpy as np
import HandTrackingModule as htm
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
from dao.mongodb_dao import MongoDAO
from datetime import datetime

# Configuración Pycaw [cite: 20]
devices = AudioUtilities.GetSpeakers()
interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
volume = cast(interface, POINTER(IAudioEndpointVolume))
vol_range = volume.GetVolumeRange()
min_vol, max_vol = vol_range[0], vol_range[1]

# Inicialización
cap = cv2.VideoCapture(0)
detector = htm.HandDetector(detection_con=0.7)
dao = MongoDAO()
session_start = datetime.now()

while True:
    success, img = cap.read()
    img = detector.find_hands(img)
    lm_list = detector.find_position(img, draw=False)

    db_text = "DB: OK" if dao.status else "DB: --"
    cv2.putText(img, db_text, (10, 50), cv2.FONT_HERSHEY_PLAIN, 2, (0, 255, 0) if dao.status else (0, 0, 255), 2)

    if len(lm_list) != 0:
        fingers = detector.fingers_up()

        # Solo ajusta si el meñique (punto 4 en lista fingers) está bajado
        if fingers[4] == 0:
            # Distancia entre Pulgar(4) e Índice(8) [cite: 12, 28]
            x1, y1 = lm_list[4][1], lm_list[4][2]
            x2, y2 = lm_list[8][1], lm_list[8][2]
            length = np.hypot(x2 - x1, y2 - y1)

            # Mapeo de distancia (ej: 50-300) a volumen del sistema [cite: 29, 39]
            vol = np.interp(length, [50, 300], [min_vol, max_vol])
            prev_vol = volume.GetMasterVolumeLevel()
            volume.SetMasterVolumeLevel(vol, None)

            # Registrar evento en MongoDB [cite: 14, 32]
            dao.insert_volume_event({
                "timestamp": datetime.now(),
                "prev_vol": prev_vol,
                "new_vol": vol,
                "distance": length
            })

    cv2.imshow("Control de Volumen", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        # Registrar fin de sesión [cite: 31, 41]
        dao.insert_session({
            "start": session_start,
            "end": datetime.now(),
            "duration": (datetime.now() - session_start).total_seconds()
        })
        break

cap.release()
cv2.destroyAllWindows()