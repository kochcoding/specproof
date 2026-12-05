from pathlib import Path

from nachweis import junit, kennungen, manuell, matrix, oft
from nachweis.stand import Stand

STAND = Stand("baseline/1.0", "abc123", "2026-12-04T18:00:00+01:00", False)


def anforderung(kennung: str, titel: str = "Titel") -> kennungen.Anforderung:
    return kennungen.Anforderung(Path("spec.md"), 1, titel, (kennung,), True)


def element(kennung: str, needs: tuple[str, ...], *abdeckungen: oft.Abdeckung) -> oft.Element:
    return oft.Element(kennung, "openspec/specs/x/spec.md", True, (), needs, abdeckungen)


def abdeckung(name: str, passend: bool = True, art: str = "utest") -> oft.Abdeckung:
    return oft.Abdeckung(art, name, "1", passend)


def ergebnis(name: str, status: str) -> junit.TestErgebnis:
    return junit.TestErgebnis(name, status, "2026-12-04", "tests.x")


def nachweis(kennung: str, urteil: str = "bestanden", art: str = "meas") -> manuell.ManuellerNachweis:
    return manuell.ManuellerNachweis(
        Path("nachweise/mp-01.toml"), kennung, art, "messung", "v1.1", "2026-12-03", "M. Muster", urteil
    )


def eine_zeile(anf, elem, ergebnisse=None, nachweise=()) -> matrix.Zeile:
    m = matrix.erzeuge([anf], [elem], junit.Testergebnisse((ergebnisse or {}).values()), list(nachweise), STAND)
    (zeile,) = m.zeilen
    return zeile


def test_alles_bestanden_ist_erfuellt():
    z = eine_zeile(
        anforderung("req~a~1"),
        element("req~a~1", ("impl", "utest"), abdeckung("test_a")),
        {"test_a": ergebnis("test_a", junit.BESTANDEN)},
    )
    assert z.ergebnis == matrix.ERFUELLT and z.methoden == ("Test",)
    assert z.belege == (matrix.Beleg("utest", "test_a", matrix.B_BESTANDEN, "abc123", "2026-12-04"),)


# [utest~test_ein_test_von_zweien_schlaegt_fehl~1->req~ergebnis-durchgefallen~1]
def test_ein_test_von_zweien_schlaegt_fehl():
    z = eine_zeile(
        anforderung("req~a~1"),
        element("req~a~1", ("utest",), abdeckung("test_gut"), abdeckung("test_rot")),
        {"test_gut": ergebnis("test_gut", junit.BESTANDEN), "test_rot": ergebnis("test_rot", junit.FEHLGESCHLAGEN)},
    )
    assert z.ergebnis == matrix.NICHT_ERFUELLT
    assert matrix.Beleg("utest", "test_rot", matrix.B_DURCHGEFALLEN, "abc123", "2026-12-04") in z.belege


# [utest~test_fehler_im_test_zaehlt_als_durchgefallen~1->req~ergebnis-durchgefallen~1]
def test_fehler_im_test_zaehlt_als_durchgefallen():
    z = eine_zeile(
        anforderung("req~a~1"),
        element("req~a~1", ("utest",), abdeckung("test_a")),
        {"test_a": ergebnis("test_a", junit.FEHLER)},
    )
    assert z.ergebnis == matrix.NICHT_ERFUELLT


# [utest~test_test_ohne_ergebnis_ist_nicht_geprueft~1->req~ergebnis-fehlt~1]
def test_test_ohne_ergebnis_ist_nicht_geprueft():
    z = eine_zeile(anforderung("req~a~1"), element("req~a~1", ("utest",), abdeckung("test_a")), {})
    assert z.ergebnis == matrix.NICHT_GEPRUEFT
    assert z.belege[0].ergebnis == matrix.B_KEIN_ERGEBNIS


# [utest~test_ein_test_ohne_ergebnis_neben_bestandenem_ist_nicht_geprueft~1->req~ergebnis-fehlt~1]
def test_ein_test_ohne_ergebnis_neben_bestandenem_ist_nicht_geprueft():
    # Ein zweiter, bestandener Test darf ein fehlendes Ergebnis nicht verdecken.
    z = eine_zeile(
        anforderung("req~a~1"),
        element("req~a~1", ("utest",), abdeckung("test_gut"), abdeckung("test_fehlt")),
        {"test_gut": ergebnis("test_gut", junit.BESTANDEN)},
    )
    assert z.ergebnis == matrix.NICHT_GEPRUEFT


def test_altes_messprotokoll_neben_neuem_blockiert_nicht():
    z = eine_zeile(
        anforderung("req~m~2"),
        element("req~m~2", ("meas",)),
        nachweise=[nachweis("req~m~1", "nicht bestanden"), nachweis("req~m~2")],
    )
    assert z.ergebnis == matrix.ERFUELLT


# [utest~test_uebersprungener_test_ist_nicht_geprueft~1->req~ergebnis-fehlt~1]
def test_uebersprungener_test_ist_nicht_geprueft():
    z = eine_zeile(
        anforderung("req~a~1"),
        element("req~a~1", ("utest",), abdeckung("test_a")),
        {"test_a": ergebnis("test_a", junit.UEBERSPRUNGEN)},
    )
    assert z.ergebnis == matrix.NICHT_GEPRUEFT


# [utest~test_verlangte_art_ohne_beleg_ist_nicht_geprueft~1->req~ergebnis-fehlt~1]
def test_verlangte_art_ohne_beleg_ist_nicht_geprueft():
    z = eine_zeile(
        anforderung("req~a~1"),
        element("req~a~1", ("utest", "meas"), abdeckung("test_a")),
        {"test_a": ergebnis("test_a", junit.BESTANDEN)},
    )
    assert z.ergebnis == matrix.NICHT_GEPRUEFT and z.methoden == ("Test", "Messung")


def test_ohne_verlangte_nachweisart_ist_nicht_geprueft():
    z = eine_zeile(anforderung("req~a~1"), element("req~a~1", ("impl",)))
    assert z.ergebnis == matrix.NICHT_GEPRUEFT and z.hinweis == "keine Nachweisart verlangt"


def test_vollstaendiges_messprotokoll_erfuellt():
    z = eine_zeile(anforderung("req~m~1"), element("req~m~1", ("meas",)), nachweise=[nachweis("req~m~1")])
    assert z.ergebnis == matrix.ERFUELLT
    assert z.belege == (matrix.Beleg("meas", "mp-01.toml", matrix.B_BESTANDEN, "v1.1", "2026-12-03", "M. Muster"),)


def test_messung_nicht_bestanden():
    z = eine_zeile(anforderung("req~m~1"), element("req~m~1", ("meas",)), nachweise=[nachweis("req~m~1", "nicht bestanden")])
    assert z.ergebnis == matrix.NICHT_ERFUELLT


# [utest~test_messprotokoll_zur_alten_revision_ist_veraltet~1->req~veraltete-revision~1]
def test_messprotokoll_zur_alten_revision_ist_veraltet():
    z = eine_zeile(anforderung("req~m~2"), element("req~m~2", ("meas",)), nachweise=[nachweis("req~m~1")])
    assert z.ergebnis == matrix.NICHT_GEPRUEFT
    assert z.belege[0].ergebnis == matrix.B_VERALTET


# [utest~test_durchgefallener_beleg_zur_alten_revision_zaehlt_nicht~1->req~veraltete-revision~1]
def test_durchgefallener_beleg_zur_alten_revision_zaehlt_nicht():
    z = eine_zeile(
        anforderung("req~m~2"), element("req~m~2", ("meas",)), nachweise=[nachweis("req~m~1", "nicht bestanden")]
    )
    assert z.ergebnis == matrix.NICHT_GEPRUEFT


# [utest~test_test_zur_alten_revision_ist_veraltet~1->req~veraltete-revision~1]
def test_test_zur_alten_revision_ist_veraltet():
    z = eine_zeile(
        anforderung("req~a~2"),
        element("req~a~2", ("utest",), abdeckung("test_a", passend=False)),
        {"test_a": ergebnis("test_a", junit.BESTANDEN)},
    )
    assert z.ergebnis == matrix.NICHT_GEPRUEFT and z.belege[0].ergebnis == matrix.B_VERALTET


def test_nicht_eingelesene_anforderung_ist_nicht_geprueft():
    m = matrix.erzeuge([anforderung("req~a~1")], [], {}, [], STAND)
    assert m.zeilen[0].ergebnis == matrix.NICHT_GEPRUEFT and "nicht eingelesen" in m.zeilen[0].hinweis


def test_nachweis_zu_unbekannter_anforderung_ist_hinweis():
    m = matrix.erzeuge([anforderung("req~a~1")], [element("req~a~1", ("utest",))], {}, [nachweis("req~gibts-nicht~1")], STAND)
    assert m.hinweise == ["mp-01.toml: Nachweis zu unbekannter Anforderung req~gibts-nicht~1"]


def test_anzahl_je_ergebnis():
    m = matrix.Matrix(
        STAND,
        [
            matrix.Zeile("req~a", "1", "A", (), (), matrix.ERFUELLT),
            matrix.Zeile("req~b", "1", "B", (), (), matrix.NICHT_GEPRUEFT),
        ],
    )
    assert m.anzahl() == {matrix.ERFUELLT: 1, matrix.NICHT_ERFUELLT: 0, matrix.NICHT_GEPRUEFT: 1}


# [utest~test_mehrdeutiger_verweis_ist_nicht_geprueft~1->req~test-zuordnung~1]
def test_mehrdeutiger_verweis_ist_nicht_geprueft():
    ergebnisse = junit.Testergebnisse(
        [junit.TestErgebnis("test_init", junit.BESTANDEN, "2026-12-04", "tests.a"),
         junit.TestErgebnis("test_init", junit.BESTANDEN, "2026-12-04", "tests.b")]
    )
    m = matrix.erzeuge(
        [anforderung("req~a~1")], [element("req~a~1", ("impl", "utest"), abdeckung("test_init"))], ergebnisse, [], STAND
    )
    (z,) = m.zeilen
    assert z.ergebnis == matrix.NICHT_GEPRUEFT
    (b,) = z.belege
    assert b.ergebnis == matrix.B_MEHRDEUTIG and "tests.a" in b.bezeichnung and "tests.b" in b.bezeichnung


# [utest~test_verweis_mit_gruppe_belegt_die_anforderung~1->req~test-zuordnung~1]
def test_verweis_mit_gruppe_belegt_die_anforderung():
    ergebnisse = junit.Testergebnisse(
        [junit.TestErgebnis("Init", junit.BESTANDEN, "2026-12-04", "Zaehler"),
         junit.TestErgebnis("Init", junit.FEHLGESCHLAGEN, "2026-12-04", "Alarm")]
    )
    m = matrix.erzeuge(
        [anforderung("req~a~1")], [element("req~a~1", ("impl", "utest"), abdeckung("Zaehler.Init"))], ergebnisse, [], STAND
    )
    assert m.zeilen[0].ergebnis == matrix.ERFUELLT
