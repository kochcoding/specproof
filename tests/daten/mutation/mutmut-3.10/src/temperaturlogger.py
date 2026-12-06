"""Temperaturlogger (Variante fuer die mutmut-Probe)."""

GRENZE_GRAD = 28.0


def alarm(temperatur_grad: float) -> bool:
    return temperatur_grad > GRENZE_GRAD


def mittelwert(werte: list[float]) -> float:
    if not werte:
        return 0.0
    return sum(werte) / len(werte)


def formatiere(temperatur_grad: float) -> str:
    return f"{temperatur_grad:.1f} Grad"


class Logger:
    def __init__(self) -> None:
        self.werte: list[float] = []

    def erfasse(self, wert: float) -> bool:
        self.werte.append(wert)
        return alarm(wert)
