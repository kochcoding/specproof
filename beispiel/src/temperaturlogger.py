"""Temperaturlogger: Alarm bei Übertemperatur."""

GRENZE_GRAD = 28.0
# Eingebundene Version des Sensormoduls; muss zur Stückliste bestandteile.toml passen.
SENSORMODUL = "2.1.0"


# [impl->req~SAF-0001~1]
def alarm(temperatur_grad: float) -> bool:
    """Alarm, sobald die Temperatur die Grenze überschreitet; genau an der Grenze noch nicht."""
    return temperatur_grad > GRENZE_GRAD
