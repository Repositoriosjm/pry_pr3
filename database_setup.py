import sqlite3
import random
import numpy as np

def inicializar_geosfera():
    conn = sqlite3.connect('agro_data.db')
    cursor = conn.cursor()

    
    cursor.execute('DROP TABLE IF EXISTS mercado')
    cursor.execute('DROP TABLE IF EXISTS cultivos')

    cursor.execute('''
        CREATE TABLE cultivos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT, pais_origen TEXT, region_clima TEXT,
            t_min REAL, t_max REAL, precip_min REAL, precip_max REAL,
            hum_min REAL, hum_max REAL, rad_min REAL, rad_max REAL,
            viento_max REAL, suelo_temp_opt REAL
        )
    ''')

    cursor.execute('''
        CREATE TABLE mercado (
            cultivo_id INTEGER, precio_usd REAL, costo_ha_usd REAL, 
            ton_ha REAL, margen_porcentaje REAL,
            FOREIGN KEY(cultivo_id) REFERENCES cultivos(id)
        )
    ''')

    
    biomas = [
        ("Trigo Invierno", "Rusia", "Boreal", -5, 18, 300, 800, 40, 70, 2, 5, 45, 8, 300, 800, 6),
        ("Cacao Criollo", "Costa de Marfil", "Ecuatorial", 22, 32, 1500, 2500, 75, 95, 4, 7, 15, 26, 3500, 1500, 1.2),
        ("Vid (Uva)", "Francia", "Mediterráneo", 15, 28, 400, 900, 50, 70, 5, 9, 30, 20, 1200, 4000, 12),
        ("Maíz Flint", "EE.UU.", "Templado", 18, 30, 600, 1200, 60, 80, 5, 8, 40, 22, 220, 1100, 10),
        ("Arroz Paddy", "Vietnam", "Monzónico", 20, 35, 1200, 3000, 70, 90, 4, 7, 25, 25, 450, 900, 7),
        ("Olivo", "España", "Semiárido", 10, 35, 250, 600, 30, 60, 6, 10, 50, 22, 1500, 2500, 4),
        ("Papa Russet", "Perú", "Andino Alto", 7, 18, 500, 1000, 60, 85, 3, 6, 35, 12, 400, 3000, 35),
        ("Café Geisha", "Etiopía", "Tropical Altura", 16, 24, 1200, 2200, 60, 80, 4, 7, 20, 20, 15000, 8000, 1.5),
        ("Dátil", "Egipto", "Desértico", 20, 45, 50, 300, 10, 40, 7, 11, 60, 28, 2000, 1200, 8),
        ("Quinoa", "Bolivia", "Puna", 0, 20, 200, 500, 40, 70, 5, 9, 55, 10, 2500, 1000, 2),
        ("Palma Aceitera", "Indonesia", "Tropical Húmedo", 22, 33, 1800, 3500, 70, 95, 5, 8, 20, 26, 150, 1200, 22),
        ("Cerezo", "Chile", "Templado Frío", 5, 22, 600, 1100, 50, 75, 4, 8, 30, 15, 5000, 9000, 10)
    ]

    for b in biomas:
        for i in range(50): 
            nombre_var = f"{b[0]} Sub-Var {chr(65+(i%26))}{i//26}"
           
            t_min = b[3] + random.uniform(-2, 2)
            t_max = b[4] + random.uniform(-2, 2)
            
            cursor.execute('''INSERT INTO cultivos VALUES (NULL,?,?,?,?,?,?,?,?,?,?,?,?,?)''',
                (nombre_var, b[1], b[2], t_min, t_max, b[5], b[6], b[7], b[8], b[9], b[10], b[11], b[12]))
            
            c_id = cursor.lastrowid
            # Calcular margen financiero
            ingreso = b[13] * b[15]
            margen = ((ingreso - b[14]) / ingreso) * 100
            cursor.execute('INSERT INTO mercado VALUES (?,?,?,?,?)',
                (c_id, b[13] + random.uniform(-50, 50), b[14], b[15] + random.uniform(-1, 1), margen))

    conn.commit()
    conn.close()
    print("🌍 Geosfera cargada: 600 registros listos en 'agro_data.db'")

inicializar_geosfera()