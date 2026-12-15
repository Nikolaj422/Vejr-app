# Byer samt deres koordinater
STATIONS = {
    "Copenhagen": (55.6759, 12.5655),
    "Aarhus": (56.1567, 10.2108),
    "Odense": (55.3959, 10.3883),
    "Berlin": (52.5200, 13.4050),
    "Paris": (48.8566, 2.3522),
    "Madrid": (40.4168, -3.7038),
    "Rome": (41.9028, 12.4964),
    "Stockholm": (59.3293, 18.0686),
}

#  de forskellig Parametre vi ønsker at kigge på
PARAMETERS = {
    "CO₂": {"column": "carbon_dioxide", "unit": "ppm"},
    "AQI": {"column": "european_aqi", "unit": "indeks"},
    "NO₂": {"column": "nitrogen_dioxide", "unit": "μg/m³"},
    "PM10": {"column": "pm10", "unit": "μg/m³"},
    "PM2.5": {"column": "pm2_5", "unit": "μg/m³"},
}

# hvor mange dage man kan kigge tilbage og højst 92 dage
HISTORY_DAYS = [7, 14, 30, 60, 92]