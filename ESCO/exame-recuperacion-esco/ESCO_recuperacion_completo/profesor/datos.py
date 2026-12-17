REGISTROS_ENVIOS = [
    {"id_envio": "ENV-101", "cliente": "PREMIUM",
     "servicio": "EXPRESS", "destino": "NACIONAL",
     "peso_kg": 12.5, "distancia_km": 150, "entregado": True},

    {"id_envio": "ENV-102", "cliente": "PARTICULAR",
     "servicio": "ESTANDAR", "destino": "NACIONAL",
     "peso_kg": -5.0, "distancia_km": 80, "entregado": False},

    {"id_envio": "ENV-103", "cliente": "EMPRESA",
     "servicio": "ESTANDAR", "destino": "INTERNACIONAL",
     "peso_kg": 25.0, "distancia_km": 1200, "entregado": True},

    {"id_envio": "ENV-104", "cliente": "PARTICULAR",
     "servicio": "EXPRESS", "destino": "INTERNACIONAL",
     "peso_kg": 8.0, "distancia_km": 850, "entregado": False},

    {"id_envio": "CORRUPTO", "cliente": "DESCONOCIDO"},

    {"id_envio": "ENV-105", "cliente": "PREMIUM",
     "servicio": "ESTANDAR", "destino": "NACIONAL",
     "peso_kg": 18.0, "distancia_km": 90, "entregado": True},

    {"id_envio": "ENV-106", "cliente": "EMPRESA",
     "servicio": "EXPRESS", "destino": "NACIONAL",
     "peso_kg": 25.0, "distancia_km": 180, "entregado": False},

    {"id_envio": "ENV-107", "cliente": "PARTICULAR",
     "servicio": "ESTANDAR", "destino": "NACIONAL",
     "peso_kg": 10.0, "distancia_km": 180, "entregado": True}
]

ALMACEN = [
    12.5,
    [25.0, 8.0, [32.0, 15.0]],
    [18.0, [45.0, [5.0, 22.0]]],
    [],
    10.0
]

LOTE_REGISTROS = [
    {"id_envio": "ENV-201", "peso_kg": "12.5",
     "distancia_km": "150"},
    {"id_envio": "ENV-202", "peso_kg": "error",
     "distancia_km": "80"},
    {"id_envio": "ENV-203", "peso_kg": "-5",
     "distancia_km": "320"},
    {"id_envio": "ENV-204", "peso_kg": "18.5"},
    {"id_envio": "ENV-205", "peso_kg": None,
     "distancia_km": "90"},
    {"id_envio": "ENV-206", "peso_kg": "25",
     "distancia_km": "0"},
    {"id_envio": "ENV-207", "peso_kg": "20",
     "distancia_km": "450"}
]
