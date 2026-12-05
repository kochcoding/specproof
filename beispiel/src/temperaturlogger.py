"""Temperaturlogger: Alarm bei Übertemperatur."""

GRENZE_GRAD = 28.0


# [impl->req~alarm~1]
def alarm(temperatur_grad: float) -> bool:
    """Alarm, sobald die Temperatur die Grenze überschreitet; genau an der Grenze noch nicht."""
    return temperatur_grad > GRENZE_GRAD
