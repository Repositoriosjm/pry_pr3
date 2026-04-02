import sqlite3
import numpy as np
import threading

class MotorAnalisisIA:
    def __init__(self, datos_api):
        """
        datos_api: {'tMed', 'tMax', 'tMin', 'lluvia', 'solar', 'hum', 'viento', 'presion', 'suelo'}
        """
        self.clima_input = datos_api
        self.recomendaciones = []
        self._lock = threading.Lock()

    def procesar_compatibilidad_global(self):
        def calcular():
            conn = sqlite3.connect('agro_data.db')
            cursor = conn.cursor()
            cursor.execute('''
                SELECT c.*, m.precio_usd, m.costo_ha_usd, m.ton_ha, m.margen_porcentaje 
                FROM cultivos c JOIN mercado m ON c.id = m.cultivo_id
            ''')
            db_data = cursor.fetchall()
            conn.close()

            
            v_usuario = np.array([
                self.clima_input['tMed'], 
                self.clima_input['lluvia'], 
                self.clima_input['hum'], 
                self.clima_input['solar'],
                self.clima_input['viento'],
                self.clima_input['suelo']
            ])

            resultados_locales = []

            for reg in db_data:
                v_min = np.array([reg[4], reg[6], reg[8], reg[10], 0, reg[13]-3])
                v_max = np.array([reg[5], reg[7], reg[9], reg[11], reg[12], reg[13]+3])

                fuera_min = np.maximum(0, v_min - v_usuario)
                fuera_max = np.maximum(0, v_usuario - v_max)
                distancia_total = np.sum(fuera_min + fuera_max)

                score = 100 * (1 - (distancia_total / (np.sum(v_max) * 0.15))) 
                score = max(0, min(100, score))

                if score > 65:
                    resultados_locales.append({
                        "id": reg[0],
                        "nombre": reg[1],
                        "origen": reg[2],
                        "bioma": reg[3],
                        "score": round(score, 2),
                        "precio": reg[14],
                        "costo": reg[15],
                        "ton": reg[16],
                        "margen": round(reg[17], 1)
                    })

            
            with self._lock:
                self.recomendaciones = sorted(
                    resultados_locales, 
                    key=lambda x: (x['score'], x['margen']), 
                    reverse=True
                )[:10]

        
        worker = threading.Thread(target=calcular)
        worker.start()
        worker.join() 
        return self.recomendaciones

if __name__ == "__main__":
    clima_test = {
        'tMed': 12, 'tMax': 18, 'tMin': 5, 
        'lluvia': 600, 'hum': 65, 'solar': 5, 
        'viento': 25, 'suelo': 10
    }
    ia = MotorAnalisisIA(clima_test)
    top_crops = ia.procesar_compatibilidad_global()
    for c in top_crops:
        print(f"Match: {c['score']}% | Cultivo: {c['nombre']} ({c['origen']}) | Margen: {c['margen']}%")