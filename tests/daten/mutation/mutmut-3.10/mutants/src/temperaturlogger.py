"""Temperaturlogger (Variante fuer die mutmut-Probe)."""

GRENZE_GRAD = 28.0
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x_alarm__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_alarm__mutmut)
def alarm(temperatur_grad: float) -> bool:
    return temperatur_grad > GRENZE_GRAD


def x_alarm__mutmut_orig(temperatur_grad: float) -> bool:
    return temperatur_grad > GRENZE_GRAD


def x_alarm__mutmut_1(temperatur_grad: float) -> bool:
    return temperatur_grad >= GRENZE_GRAD

mutants_x_alarm__mutmut['_mutmut_orig'] = x_alarm__mutmut_orig # type: ignore # mutmut generated
mutants_x_alarm__mutmut['x_alarm__mutmut_1'] = x_alarm__mutmut_1 # type: ignore # mutmut generated
mutants_x_mittelwert__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_mittelwert__mutmut)
def mittelwert(werte: list[float]) -> float:
    if not werte:
        return 0.0
    return sum(werte) / len(werte)


def x_mittelwert__mutmut_orig(werte: list[float]) -> float:
    if not werte:
        return 0.0
    return sum(werte) / len(werte)


def x_mittelwert__mutmut_1(werte: list[float]) -> float:
    if werte:
        return 0.0
    return sum(werte) / len(werte)


def x_mittelwert__mutmut_2(werte: list[float]) -> float:
    if not werte:
        return 1.0
    return sum(werte) / len(werte)


def x_mittelwert__mutmut_3(werte: list[float]) -> float:
    if not werte:
        return 0.0
    return sum(werte) * len(werte)


def x_mittelwert__mutmut_4(werte: list[float]) -> float:
    if not werte:
        return 0.0
    return sum(None) / len(werte)

mutants_x_mittelwert__mutmut['_mutmut_orig'] = x_mittelwert__mutmut_orig # type: ignore # mutmut generated
mutants_x_mittelwert__mutmut['x_mittelwert__mutmut_1'] = x_mittelwert__mutmut_1 # type: ignore # mutmut generated
mutants_x_mittelwert__mutmut['x_mittelwert__mutmut_2'] = x_mittelwert__mutmut_2 # type: ignore # mutmut generated
mutants_x_mittelwert__mutmut['x_mittelwert__mutmut_3'] = x_mittelwert__mutmut_3 # type: ignore # mutmut generated
mutants_x_mittelwert__mutmut['x_mittelwert__mutmut_4'] = x_mittelwert__mutmut_4 # type: ignore # mutmut generated


def formatiere(temperatur_grad: float) -> str:
    return f"{temperatur_grad:.1f} Grad"
mutants_xǁLoggerǁ__init____mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁLoggerǁerfasse__mutmut: MutantDict = {}  # type: ignore # mutmut generated


class Logger:
    @_mutmut_mutated(mutants_xǁLoggerǁ__init____mutmut)
    def __init__(self) -> None:
        self.werte: list[float] = []
    def xǁLoggerǁ__init____mutmut_orig(self) -> None:
        self.werte: list[float] = []
    def xǁLoggerǁ__init____mutmut_1(self) -> None:
        self.werte: list[float] = None

    @_mutmut_mutated(mutants_xǁLoggerǁerfasse__mutmut)
    def erfasse(self, wert: float) -> bool:
        self.werte.append(wert)
        return alarm(wert)

    def xǁLoggerǁerfasse__mutmut_orig(self, wert: float) -> bool:
        self.werte.append(wert)
        return alarm(wert)

    def xǁLoggerǁerfasse__mutmut_1(self, wert: float) -> bool:
        self.werte.append(None)
        return alarm(wert)

    def xǁLoggerǁerfasse__mutmut_2(self, wert: float) -> bool:
        self.werte.append(wert)
        return alarm(None)

mutants_xǁLoggerǁ__init____mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(Logger, 'xǁLoggerǁ__init____mutmut_orig') # type: ignore # mutmut generated
mutants_xǁLoggerǁ__init____mutmut['xǁLoggerǁ__init____mutmut_1'] = _mutmut_get_class_attribute(Logger, 'xǁLoggerǁ__init____mutmut_1') # type: ignore # mutmut generated

mutants_xǁLoggerǁerfasse__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(Logger, 'xǁLoggerǁerfasse__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁLoggerǁerfasse__mutmut['xǁLoggerǁerfasse__mutmut_1'] = _mutmut_get_class_attribute(Logger, 'xǁLoggerǁerfasse__mutmut_1') # type: ignore # mutmut generated
mutants_xǁLoggerǁerfasse__mutmut['xǁLoggerǁerfasse__mutmut_2'] = _mutmut_get_class_attribute(Logger, 'xǁLoggerǁerfasse__mutmut_2') # type: ignore # mutmut generated
